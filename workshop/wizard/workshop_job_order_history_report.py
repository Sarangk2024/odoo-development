# -*- coding: utf-8 -*-
from datetime import timedelta
from odoo import fields, models, api
from odoo.exceptions import UserError

import io
import json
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
                                 default=lambda self: self.env.company,
                                 required=True)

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
        domain = self.job_order_domain()
        job_orders = self.env['workshop.job.order'].search(domain,
                                                           order='job_date desc, id desc')
        if not job_orders:
            raise UserError("No Job Orders found for the selected filters")
        data = {
            'job_orders_ids': job_orders,
            'view_job_lines': self.view_job_lines,
            'period': dict(self._fields['period'].selection).get(self.period),
            'date_from': self.date_from,
            'date_to': self.date_to,
            'customer': (
                self.customer_id.name if self.customer_id else 'All Customers'),
            'vehicle': (
                self.vehicle_id.vin if self.vehicle_id else 'All Vehicles'),
            'company_name': self.company_id.name,
        }
        return {
            'type': 'ir.actions.report',
            'data': {'model': 'workshop.job.order.history',
                     'options': json.dumps(data,default=json_default),
                     'output_format': 'xlsx',
                     'report_name': 'WorkshopJob Order Report',
                     },
            'report_type': 'xlsx',
        }

    def get_xlsx_report(self, data, response):
        print(data['job_orders_ids'].ids)
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet()
        cell_format = workbook.add_format(
            {'font_size': '12px', 'align': 'center'})
        head = workbook.add_format(
            {'align': 'center', 'bold': True, 'font_size': '20px'})
        txt = workbook.add_format({'font_size': '10px', 'align': 'center'})
        sheet.merge_range('B2:I3', 'Job Order Report', head)
        sheet.merge_range('A4:B4', 'Customer:', cell_format)
        sheet.merge_range('C4:D4', data['job_orders_ids'], txt)
        sheet.merge_range('A5:B5', 'Jobs', cell_format)
        for i, job in enumerate(data['job_orders_ids'],start=5):
            sheet.merge_range(f'C{i}:D{i}', job, txt)
        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()

