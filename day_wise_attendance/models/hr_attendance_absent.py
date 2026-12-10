# -*- coding: utf-8 -*-
from datetime import timedelta
from odoo import fields, models


class HrAttendance(models.Model):
    '''absentees model'''
    _name = 'hr.attendance.absent'
    _inherit = 'hr.attendance'

    absent_date = fields.Date("Absent Date", required=True,
                              default=fields.Date.today)

    def _cron_action_absentees(self):
        '''finding absentees logic'''
        today = fields.Date.today()
        employees = self.env['hr.employee'].search([])
        attendance = self.env['hr.attendance'].search([
            ('check_in', '>=', fields.Datetime.to_datetime(today)),
            ('check_in', '<',
             fields.Datetime.to_datetime(today) + timedelta(days=1))])
        for employee in employees:
            employee_attendance = attendance.filtered(
                lambda att: att.employee_id.id == employee.id)
            absent = self.search([('employee_id', '=', employee.id),
                                  ('absent_date', '=', today)], limit=1)
            if not employee_attendance:
                if not absent:
                    self.create({
                        'employee_id': employee.id,
                        'check_in': fields.Datetime.now(),
                        'absent_date': today
                    })
            else:
                absent.unlink()
