# -*- coding: utf-8 -*-

from datetime import timedelta
from odoo import fields, models
from odoo.exceptions import UserError


class WorkshopJobOrderHistory(models.TransientModel):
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

    def date_domain(self):
        """Find date domain based on selected period."""
        self.ensure_one()
        today = fields.Date.today()
        date_to = today
        if self.period == 'all':
            return 0
        if self.period == 'today':
            date_from = today
        elif self.period == 'this_week':
            date_from = today - timedelta(days=today.weekday())
        elif self.period == 'this_month':
            date_from = today.replace(day=1)
        else:
            date_from = self.date_from
            date_to = self.date_to
            if date_from and date_from > date_to:
                raise UserError("Start Date cannot be greater than End Date.")
            if date_from:
                return [
                    ('job_date', '>=', date_from),
                    ('job_date', '<=', date_to),
                ]
            return [
                ('job_date', '<=', date_to)
            ]

    def job_order_domain(self):
        """find customer and vehilce job order search domain."""
        self.ensure_one()
        domain = self.date_domain()
        if not domain:
            return []
        if self.customer_id:
            domain.append(('customer_id', '=', self.customer_id.id))
        if self.vehicle_id:
            domain.append(('vehicle_id', '=', self.vehicle_id.id))
        if self.company_id:
            domain.append(('company_id', '=', self.company_id.id))
        return domain

    def action_print(self):
        """Printing Job Order History PDF."""
        self.ensure_one()
        domain = self.job_order_domain()
        job_orders = self.env['workshop.job.order'].search(
            domain, order='job_date desc, id desc')
        data ={
            'job_orders_ids': job_orders.ids,
            'view_job_lines': self.view_job_lines,
            'date_from': self.date_from,
            'date_to': self.date_to,
            'customer_id': self.customer_id.id,
            'vehicle_id': self.vehicle_id.id,
            'company_id': self.company_id.id,
            'period': self.period
        }
        if not job_orders:
            raise UserError("No Job Orders found for the selected filters.")
        return self.env.ref(
            'workshop.action_report_job_order_history'
        ).report_action([], data=data)
