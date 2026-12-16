# -*- coding: utf-8 -*-
from odoo import models, fields


class ProjectTaskType(models.Model):
    '''Project Task stage inherit model'''
    _inherit = 'project.task.type'

    default_duration = fields.Integer(string='Default Duration',default=0)