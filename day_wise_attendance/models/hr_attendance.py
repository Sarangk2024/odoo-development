# -*- coding: utf-8 -*-
from odoo import models,api


class HrAttendanceAbsent(models.Model):
    _inherit = "hr.attendance"

    @api.model_create_multi
    def create(self, vals_list):
        record = super().create(vals_list)
        for attendance in record:
            absent = self.env['hr.attendance.absent'].search([
                ('employee_id', '=', attendance.employee_id.id),
                ('absent_date', '=', attendance.check_in.date())], limit=1)
            if absent:
                absent.unlink()
        return record