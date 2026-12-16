# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import timedelta


class ProjectTask(models.Model):
    '''Project task  inherited model for deadline calculation'''
    _inherit = 'project.task'

    @api.model_create_multi
    def create(self, vals_list):
        '''create method override to find the default deadline'''
        for vals in vals_list:
            if vals.get('stage_id'):
                stage = self.env['project.task.type'].browse(vals['stage_id'])
                if stage.default_duration:
                    vals['date_deadline'] = fields.Date.today() + timedelta(
                        days=stage.default_duration)
        tasks = super().create(vals_list)
        return tasks

    def action_automate_deadline(self):
        '''stage change deadline finding'''
        self.date_deadline = fields.Date.today() + timedelta(
            days=self.stage_id.default_duration)
