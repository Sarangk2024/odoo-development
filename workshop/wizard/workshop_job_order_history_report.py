# -*- coding: utf-8 -*-
import io
import json
from datetime import timedelta
from odoo import fields, models, api
from odoo.exceptions import UserError
import xlsxwriter
from odoo.tools import json_default


class WorkshopJobOrderHistory(models.TransientModel):
    '''report management wizard model'''
    _name = "workshop.job.order.history"
    _description = "Workshop Job Order History"


    period = fields.Selection([
        ('today', 'Today'),
        ('this_week', 'This Week'),
        ('this_month', 'This Month'),
        ('custom', 'Custom'),
        ('all', 'All'),
    ], string="Period Type", default='this_month', required=True)
    date_from = fields.Date(string="Start Date")
    date_to = fields.Date(string="End Date")
    customer_id = fields.Many2one('res.partner', string="Customer")
    vehicle_id = fields.Many2one('vehicle.management',
                                 string="Vehicle",
                                 domain="[('owner_id', '=', customer_id)]")
    view_job_lines = fields.Boolean(string="View Job Lines", default=True)
    company_id = fields.Many2one('res.company', string="Company",
                                 default=lambda self: self.env.company,)

    @api.onchange('vehicle_id')
    def _onchange_vehicle_id(self):
        '''finding customer through vehicle'''
        if self.vehicle_id:
            self.customer_id = self.vehicle_id.owner_id

    @api.onchange('customer_id')
    def _onchange_customer_id(self):
        '''finding vehicle through customer'''
        if self.vehicle_id and self.vehicle_id.owner_id != self.customer_id:
            self.vehicle_id = False

    def get_report_dates(self):
        '''to get the report date values'''
        self.ensure_one()
        today = fields.Date.today()
        if self.period == 'today':
            return today, today
        elif self.period == 'this_week':
            date_from = today - timedelta(days=today.weekday())
            date_to = date_from + timedelta(days=6)
            return date_from, date_to
        elif self.period == 'this_month':
            date_from = today.replace(day=1)
            date_to = date_from + timedelta(days=29)
            return date_from, date_to
        elif self.period == 'custom':
            date_from = self.date_from
            date_to = self.date_to
            if date_from and date_to and date_from > date_to:
                raise UserError("Start Date cannot be greater than End Date")
            return date_from, date_to
        return False, False

    def job_order_domain(self):
        '''getting date domain'''
        self.ensure_one()
        date_from, date_to = self.get_report_dates()
        domain = []
        if date_from:
            domain.append(
                ('job_date', '>=', fields.Datetime.to_datetime(date_from)))
        if date_to:
            domain.append(('job_date', '<',
                           fields.Datetime.to_datetime(date_to) + timedelta(
                               days=1)))
        if self.customer_id:
            domain.append(('customer_id', '=', self.customer_id.id))
        if self.vehicle_id:
            domain.append(('vehicle_id', '=', self.vehicle_id.id))
        if self.company_id:
            domain.append(('company_id', '=', self.company_id.id))
        return domain

    def print_job_order_report(self, job_ids):
        '''printing report logic data passed to Abstrcat model'''
        self.ensure_one()
        date_from, date_to = self.get_report_dates()
        if self.period == 'all':
            date_from = 'All'
            date_to = 'All'
        data = {
            'job_orders_ids': job_ids,
            'view_job_lines': self.view_job_lines,
            'period': dict(self._fields['period'].selection).get(self.period),
            'date_from': date_from,
            'date_to': date_to,
            'customer': (
                self.customer_id.name if self.customer_id else 'All Customers'),
            'vehicle': (
                self.vehicle_id.vin if self.vehicle_id else 'All Vehicles'),
            'company_name': self.company_id.name,
        }

        return self.env.ref(
            'workshop.action_report_job_order_history_pdf'
        ).report_action([], data=data)

    def action_print_pdf(self):
        '''pdf report from orm way'''
        self.ensure_one()
        domain = self.job_order_domain()
        job_orders = self.env['workshop.job.order'].search(domain,
                                                           order='job_date desc, id desc')
        if not job_orders:
            raise UserError("No Job Orders found for the selected filters")
        return self.print_job_order_report(job_orders.ids)

    def action_print_sql(self):
        '''pdf report from sql way'''
        self.ensure_one()
        query = """
            SELECT wo.id
            FROM workshop_job_order wo
        """
        params = []
        if self.period == 'all':
            query += " WHERE wo.id <> 0"
        elif self.period == 'today':
            query += """ WHERE wo.job_date::DATE = CURRENT_DATE """
        elif self.period == 'this_week':
            query += """
                WHERE wo.job_date::DATE >= date_trunc('week', CURRENT_DATE)
                AND wo.job_date::DATE < date_trunc('week', CURRENT_DATE)
                    + INTERVAL '1 week'
            """
        elif self.period == 'this_month':
            query += """
                WHERE wo.job_date::DATE >= date_trunc('month', CURRENT_DATE)
                AND wo.job_date::DATE < date_trunc('month', CURRENT_DATE)
                    + INTERVAL '1 month'
            """
        elif self.period == 'custom':
            query += " WHERE wo.id <> 0"
            if self.date_from:
                query += " AND wo.job_date::DATE >= %s"
                params.append(self.date_from)
            if self.date_to:
                query += " AND wo.job_date::DATE <= %s"
                params.append(self.date_to)
        if self.customer_id:
            query += " AND wo.customer_id = %s"
            params.append(self.customer_id.id)
        if self.vehicle_id:
            query += " AND wo.vehicle_id = %s"
            params.append(self.vehicle_id.id)
        if self.company_id:
            query += " AND wo.company_id = %s"
            params.append(self.company_id.id)
        query += " ORDER BY wo.job_date DESC, wo.id DESC"
        self.env.cr.execute(query, params)
        result = self.env.cr.dictfetchall()
        job_ids = [row['id'] for row in result]
        if not job_ids:
            raise UserError("No Job Orders found for the selected filters")
        return self.print_job_order_report(job_ids)

    def action_print_xlsx(self):
        '''excel report data getting logic'''
        date_from, date_to = self.get_report_dates()
        if self.period == 'all':
            date_from = 'All'
            date_to = 'All'
        domain = self.job_order_domain()
        job_orders = self.env['workshop.job.order'].search(domain,
                                                           order='job_date desc, id desc')
        if not job_orders:
            raise UserError("No Job Orders found for the selected filters")
        data = {
            'job_orders_ids': job_orders.ids,
            'view_job_lines': self.view_job_lines,
            'period': dict(self._fields['period'].selection).get(self.period),
            'date_from': date_from,
            'date_to': date_to,
            'print_date':fields.Date.today(),
            'customer': (
                self.customer_id.name if self.customer_id else 'All Customers'),
            'vehicle': (
                self.vehicle_id.vin if self.vehicle_id else 'All Vehicles'),
            'company_name': self.company_id.name or 'All',
            'company_phone': self.company_id.phone or '',
            'company_email': self.company_id.email or '',
        }
        return {
            'type': 'ir.actions.report',
            'data': {'model': 'workshop.job.order.history',
                     'options': json.dumps(data, default=json_default),
                     'output_format': 'xlsx',
                     'report_name': 'WorkshopJob Order Report',
                     },
            'report_type': 'xlsx',
        }

    def get_xlsx_report(self, data, response):
        """Generate Excel report with job orders and optional order lines."""
        job_orders_ids = data.get('job_orders_ids', [])
        job_orders = self.env['workshop.job.order'].browse(
            job_orders_ids
        ).exists()
        if not job_orders:
            raise UserError("No Job Orders found.")
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('Job Order History')
        title_format = workbook.add_format({
            'bold': True,
            'font_size': 14,
            'align': 'center'
        })
        header_format = workbook.add_format({
            'bold': True,
            'bg_color': 'green',
            'font_color': 'white',
            'border': 1,
            'align': 'center'
        })
        cell_format = workbook.add_format({
            'border': 1
        })
        total_format = workbook.add_format({
            'bold': True,
            'num_format': '$#,##0.00',
            'align': 'right',
        })
        sum_format = workbook.add_format({
            'bold': True,
            'num_format': '$#,##0.00',
            'bg_color': 'green',
            'font_color': 'white',
        })
        sheet.merge_range('A1:I1', 'Workshop Job Order History', title_format)
        sheet.write('A3', 'Period', header_format)
        sheet.write('B3', data.get('period', ''), cell_format)
        sheet.write('C3', 'Customer', header_format)
        sheet.write('D3', data.get('customer', ''), cell_format)
        sheet.write('E3', 'Vehicle', header_format)
        sheet.write('F3', data.get('vehicle', ''), cell_format)
        sheet.merge_range('G3:G5', 'Company', header_format)
        sheet.write('H3', data.get('company_name', ''), cell_format)
        sheet.write('H4', data.get('company_phone', ''), cell_format)
        sheet.write('H5', data.get('company_email', ''), cell_format)
        sheet.write('A4', 'Start Date', header_format)
        sheet.write('B4', data.get('date_from', ''), cell_format)
        sheet.write('C4', 'End Date', header_format)
        sheet.write('D4', data.get('date_to', ''), cell_format)
        sheet.write('E4', 'Print Date', header_format)
        sheet.write('F4', data.get('print_date', ''), cell_format)
        sheet.set_column('A:A', 15)
        sheet.set_column('B:B', 15)
        sheet.set_column('C:G', 20)
        sheet.set_column('H:H', 30)
        sheet.set_column('I:J', 10)
        row = 7
        if data.get('view_job_lines'):
            headers = [
                'SL No',
                'Job Order',
                'Job Date',
                'Customer',
                'Vehicle',
                'Job Type',
                'Mechanics',
                'Product',
                'Quantity',
                'Unit Price',
                'Subtotal',
            ]
            for col, heading in enumerate(headers):
                sheet.write(row, col, heading, header_format)
            row += 1
            i =1
            sum = 0
            for job in job_orders:
                sheet.write(row, 0, i, cell_format)
                sheet.write(row, 1, job.sequence or '', cell_format)
                sheet.write(row, 2, str(job.job_date or ''), cell_format)
                sheet.write(row, 3,job.customer_id.name or '',cell_format)
                sheet.write(row, 4,job.vehicle_id.vin or '',cell_format)
                sheet.write(row, 5,job.job_type_id.job_type or '',cell_format)
                sheet.write(row, 6, ', '.join(job.mechanic_ids.mapped('name')), cell_format)
                for line in job.job_order_line_ids:
                    sheet.write(row, 7,line.product_id.display_name or '', cell_format)
                    sheet.write_number(row, 8, line.quantity or 0, cell_format)
                    sheet.write_number(row, 9, line.product_unit_price or 0,cell_format)
                    row += 1
                row -=1
                sheet.write(row, 10, 'Total Amount', cell_format)
                sheet.write_number(row, 10, job.total_amount or 0, total_format)
                row += 1
                sum += job.total_amount
                i+=1
            sheet.write_number(row+1, 10, sum or 0, sum_format)
        else:
            headers = [
                'SL No',
                'Job Order',
                'Job Date',
                'Customer',
                'Vehicle',
                'Job Type',
                'Mechanics',
                'Total Amount',
            ]
            for col, heading in enumerate(headers):
                sheet.write(row, col, heading, header_format)
            row+=1
            i =1
            sum=0
            for job in job_orders:
                sheet.write(row, 0, i, cell_format)
                sheet.write(row, 1, job.sequence or '', cell_format)
                sheet.write(row, 2, str(job.job_date or ''), cell_format)
                sheet.write(row, 3,job.customer_id.name or '',cell_format)
                sheet.write(row, 4,job.vehicle_id.vin or '',cell_format)
                sheet.write(row, 5,job.job_type_id.job_type or '',cell_format)
                sheet.write(row, 6,','.join(job.mechanic_ids.mapped('name')),cell_format)
                sheet.write_number(row, 7, job.total_amount or 0,total_format)
                sum += job.total_amount
                row += 1
                i +=1
            sheet.write_number(row+1, 7, sum or 0, sum_format)
        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()
