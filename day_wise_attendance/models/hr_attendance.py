# -*- coding: utf-8 -*-
from odoo import api, fields, models


class HrAttendance(models.Model):
    _inherit = "hr.attendance"

    def action_absentess(self):
        print("dddd")
        return {
            'name': 'Absentees',
            'type': 'ir.actions.act_window',
            'view_type': 'list',
            'view_mode': 'list',
            # 'domain': [('categ_id', 'in', categories)],
            'res_model': 'hr.attendance',
            'target': 'current'
        }




























# from odoo import fields, models, api
#
#
# class HrAttendance(models.Model):
#     _inherit = 'hr.employee'
#
#     date = fields.Date(string="Date of Attendance",default=fields.Date.today())
#
#     @api.onchange('date')
#     def _onchange_date(self):
#         self._cron_day_wise_absentees()
#         self._get_calendar_attendances()
#
#     def _cron_day_wise_absentees(self):
#         employees = self.env['hr.employee'].search([])
#         for employee in employees:
#             if employee.hr_icon_display == 'presence_absent':
#                 print(employee)