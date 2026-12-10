# -*- coding: utf-8 -*-
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    '''Inheriting res.config.settings to add a new field for limit task '''
    _inherit = "res.config.settings"


    is_limit = fields.Boolean(string="Limit Task",help="To set the task limit.", config_parameter='project.is_limit')
