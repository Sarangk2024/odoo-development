# -*- coding: utf-8 -*-
from odoo import api, fields, models


class HrAttendance(models.Model):
    '''absentees model'''
    _name = 'hr.attendance.absent'
    _inherit = 'hr.attendance'

    def _cron_action_absentees(self):
        '''finding absentees logic'''
        today = fields.Datetime.now()
        employees = self.env['hr.employee'].search([('active', '=', True)])
        for employee in employees:
            attendance = self.env['hr.attendance'].search(
                [('employee_id', '=', employee.id), ('create_date', '!=', False)])
            if not attendance:
                absent =  self.search([('employee_id', '=', employee.id), ('create_date', '>=',today)])
                print(absent)
                if not absent:
                    self.create({
                        'employee_id': employee.id,
                        'check_in': today
                    })
