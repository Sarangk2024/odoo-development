# -*- coding: utf-8 -*-
from odoo import api, fields, models


class HrAttendance(models.Model):
    _name = 'hr.attendance.absent'
    _inherit = 'hr.attendance'

    employee_id = fields.Many2one('hr.employee',string='Employee')


    def _cron_action_absentees(self):
        today = fields.Datetime.now()
        employees = self.env['hr.employee'].search([('active', '=', True)])
        for employee in employees:
            attendance = self.env['hr.attendance'].search(
                [('employee_id', '=', employee.id), ('create_date', '!=', False)])
            if not attendance:
                self.create({
                    'employee_id': employee.id,
                    'check_in': today
                })
