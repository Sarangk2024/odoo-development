# -*- coding: utf-8 -*-

from odoo import fields, models, api


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    history_count = fields.Integer(string='History Count',
                                   compute='_compute_history_count')
    transfer_ids = fields.One2many('employee.transfer', 'employee_id')

    def action_view_transfer_history(self):
        '''To show the History list view when user click the smart button'''
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Transfer History',
            'res_model': 'employee.transfer',
            'view_mode': 'list,form',
            'domain': [('employee_id', 'in', self.id)]
        }

    @api.depends('history_count')
    def _compute_history_count(self):
        '''finding employees transfer history count'''
        for record in self:
            record.history_count = len(record.transfer_ids)
