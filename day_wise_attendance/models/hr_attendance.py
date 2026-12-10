# -*- coding: utf-8 -*-
from datetime import timedelta
from odoo import fields, models, api


class HrAttendance(models.Model):
    '''absentees model'''
    _name = 'hr.attendance.absent'
    _inherit = 'hr.attendance'

    absent_date = fields.Date("Absent Date", required=True,
                              default=fields.Date.today)

    def _cron_action_absentees(self):
        '''finding absentees logic'''
        today = fields.Date.today()
        employees = self.env['hr.employee'].search([('active', '=', True)])
        for employee in employees:
            attendance = self.env['hr.attendance'].search(
                [('employee_id', '=', employee.id),
                 ('check_in', '>=', fields.Datetime.to_datetime(today)),
                 ('check_in', '<',
                  fields.Datetime.to_datetime(today) + timedelta(days=1))])
            if not attendance:
                absent = self.search([('employee_id', '=', employee.id),
                                      ('absent_date', '=', today)], limit=1)
                if not absent:
                    self.create({
                        'employee_id': employee.id,
                        'check_in': fields.Datetime.now(),
                        'absent_date': today
                    })

    @api.model_create_multi
    def create(self, vals_list):
        record = super().create(vals_list)
        for attendance in record:
            absent = self.env['hr.attendance.absent'].search([
                ('employee_id', '=', attendance.employee_id.id),
                ('absent_date', '=', attendance.check_in.date())], limit=1)
            print(absent)
            if absent:
                absent.unlink()
        return record
