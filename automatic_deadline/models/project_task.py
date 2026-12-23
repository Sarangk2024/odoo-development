# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import timedelta


class ProjectTask(models.Model):
    '''Project task  inherited model for deadline '''
    _inherit = 'project.task'

    def action_automate_deadline(self):
        '''stage change deadline finding'''
        self.date_deadline = fields.Date.today() + timedelta(
            days=self.stage_id.default_duration)
