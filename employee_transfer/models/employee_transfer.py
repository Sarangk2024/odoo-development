# -*- coding: utf-8 -*-

from odoo import api, fields, models
from odoo.exceptions import UserError


class EmployeeTransfer(models.Model):
    ''' Employee Transfer Model to Manage Transfer of Employee from one Company to another '''
    _name = 'employee.transfer'
    _description = 'Employee Transfer'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string="Sequence", default="New",
                       copy=False, readonly=True, tracking=True)
    employee_id = fields.Many2one('hr.employee', string="Employee",
                                  required=True, default=lambda self: self.env.user.employee_id.id)
    from_company_id = fields.Many2one('res.company', string="From Company",
                                      required=True, tracking=True)
    to_company_id = fields.Many2one('res.company', string="To Company",required=True)
    date = fields.Date(string="Date", default=fields.Date.today, required=True,
                       readonly=True)
    status = fields.Selection([
        ('draft', 'Draft'),
        ('requested', 'Requested'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ], default='draft', tracking=True)
    is_readonly = fields.Boolean(string="Is Readonly",
                                 compute="_compute_is_readonly")
    employee_id = fields.Many2one('hr.employee', string="Employee")

    @api.onchange('employee_id')
    def _onchange_employee_id(self):
        self.from_company_id = self.employee_id.company_id.id

    @api.onchange('to_company_id')
    def _onchange_company_id(self):
        if self.from_company_id and  self.to_company_id and self.from_company_id == self.to_company_id:
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': 'Success!',
                    'message': f'Company Changed from .',
                    'type': 'success',
                    'sticky': False
                }
            }
            raise UserError("From and To Company are Cannot be same")

    def _compute_is_readonly(self):
        if self.env.user.has_group('hr.group_hr_manager'):
            self.is_readonly = False
            if self.status != 'draft':
                self.is_readonly = True
        else:
            self.is_readonly = True

    @api.model_create_multi
    def create(self, vals_list):
        ''' custom sequence  generation logic'''
        for val in vals_list:
            if val.get('name', 'New') == 'New':
                val['name'] = self.env['ir.sequence'].next_by_code(
                    'employee.transfer') or 'New'
            return super().create(val)

    def action_request(self):
        '''request button logic'''
        self.status = 'requested'

    def action_cancel(self):
        '''cancel button logic'''
        self.status = 'draft'

    def action_approve(self):
        '''approve button logic'''
        is_manager = self.env.user.has_group('hr.group_hr_manager')
        if not is_manager:
            raise UserError("Only managers can approve")
        else:
            print("else")
            employee = self.env['hr.employee'].browse([self.employee_id.id])
            employee.write({
                'company_id': self.to_company_id.id,
            })
            self.status = 'approved'
        # return {
        #     'type': 'ir.actions.client',
        #     'tag': 'display_notification',
        #     'params': {
        #         'title': 'Success!',
        #         'message': f'Company Changed from {self.from_company_id.name} to {self.to_company_id.name} .',
        #         'type': 'success',
        #         'sticky': False
        #     }
        # }

    def action_reject(self):
        '''reject button logic'''
        self.status = 'rejected'
