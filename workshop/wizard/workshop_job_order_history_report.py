# -*- coding: utf-8 -*-
from datetime import timedelta
from odoo import fields, models, api
from odoo.exceptions import UserError


class WorkshopJobOrderHistory(models.TransientModel):
    '''reporting wizard model for popup'''
    _name = "workshop.job.order.history"
    _description = "Workshop Job Order History"

    period = fields.Selection([
        ('today', 'Today'),
        ('this_week', 'This Week'),
        ('this_month', 'This Month'),
        ('custom', 'Custom'),
        ('all', 'All'),
    ], string="Period Type", default='this_month', required=True)
    date_from = fields.Date(string="Start Date", required=True)
    date_to = fields.Date(string="End Date", required=True)
    customer_id = fields.Many2one('res.partner',string="Customer")
    vehicle_id = fields.Many2one('vehicle.management',string="Vehicle",
        domain="[('owner_id', '=',customer_id )] if customer_id else []")
    view_job_lines = fields.Boolean(string="View Job Lines",default=True)
    company_id = fields.Many2one('res.company',string="Company",
        default=lambda self: self.env.company,required=True)
    check = fields.Boolean(string="Check condition",default=False)


    @api.onchange('customer_id')
    def _onchange_customer_id(self):
        '''when chnaging customer'''
        if not self.check:
            self.vehicle_id = None

    @api.onchange('vehicle_id')
    def _onchange_vehicle_id(self):
        '''finding customer from vehicle'''
        if self.vehicle_id:
            self.customer_id = self.vehicle_id.owner_id
            self.check = True

    def date_domain(self):
        '''finding date domain'''
        self.ensure_one()
        today = fields.Date.today()
        if self.period == 'all':
            return []
        elif self.period == 'today':
            date_from = today
            date_to = today
        elif self.period == 'this_week':
            date_from = today - timedelta(days=today.weekday())
            date_to = today
        elif self.period == 'this_month':
            date_from = today.replace(day=1)
            date_to = today
        else:
            date_from = self.date_from
            date_to = self.date_to or today
            if date_from and date_from > date_to:
                raise UserError(
                    "Start Date cannot be greater than End Date.")
            if date_from:
                return [
                    ('job_date', '>=', date_from),
                    ('job_date', '<=', date_to)]
            return [
                ('job_date', '<=', date_to)]
        return [
            ('job_date', '>=', date_from),
            ('job_date', '<=', date_to)]

    def job_order_domain(self):
        '''finding job order domain'''
        self.ensure_one()
        domain = self.date_domain()
        if self.customer_id:
            domain.append(('customer_id', '=', self.customer_id.id))
        if self.vehicle_id:
            domain.append(('vehicle_id', '=', self.vehicle_id.id))
        if self.company_id:
            domain.append(('company_id', '=', self.company_id.id))
        return domain

    def action_print(self):
        '''pdf print action passing data to Abstract model'''
        self.ensure_one()
        domain = self.job_order_domain()
        job_orders = self.env['workshop.job.order'].search(domain,
            order='job_date desc, id desc')
        if not job_orders:
            raise UserError("No Job Orders found for the selected filters")
        data = {
            'job_orders_ids': job_orders.ids,
            'view_job_lines': self.view_job_lines,
            'period': self.period,
            'date_from': self.date_from,
            'date_to':self.date_to,
            'customer': (self.customer_id.name if self.customer_id else 'All Customer'),
            'vehicle': (self.vehicle_id.vin if self.vehicle_id else 'All Vehicles'),
            'company_name': self.company_id.name,
        }
        return self.env.ref(
            'workshop.action_report_job_order_history'
        ).report_action([], data=data)


    def action_print_sql(self):
        '''xls reporting logic'''
        query = """ SELECT * FROM workshop_job_order"""
        if self.period == 'all':
            pass
        if self.period == 'today':
            query += """ WHERE job_date = CURRENT_DATE """
        if self.period == 'this_week':
            query += """ WHERE job_date >= date_trunc('week',CURRENT_DATE)  AND job_date < date_trunc('week',CURRENT_DATE) + INTERVAL '1 week' """
        if self.period == 'this_month':
            query += """ WHERE job_date >= date_trunc('month',CURRENT_DATE)  AND job_date < date_trunc('month',CURRENT_DATE) + INTERVAL '1 month' """
        if self.period == 'custom':
            


        self.env.cr.execute(query)
        jobs = self.env.cr.dictfetchall()
        print(jobs)
