# -*- coding: utf-8 -*-
from odoo import api, fields, models


class HrAttendance(models.Model):
    _name = 'hr.attendance.absent'
    _inherit = 'hr.attendance'

    # _unique_field_absent = models.Constraint(
    #     'UNIQUE(employee_id, date)',
    #     'The combination of Field Date and Partner must be unique!'
    # )

    def _cron_action_absentees(self):
        today = fields.Datetime.now()
        employees = self.env['hr.employee'].search([('active', '=', True)])
        for employee in employees:
            attendance = self.env['hr.attendance'].search(
                [('employee_id', '=', employee.id), ('create_date', '!=', False)])
            if not attendance:
                absent = self.env['hr.attendance.absent'].search([])
                print(absent)
                print(absent.id)

                if employee.id not in absent.id:
                    self.create({
                        'employee_id': employee.id,
                        'check_in': today
                    })
