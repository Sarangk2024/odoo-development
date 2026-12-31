# -*- coding: utf-8 -*-
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    '''Inheriting res.config.settings to add a new field for category wise discount '''
    _inherit = "res.config.settings"

    category_wise_discount = fields.Boolean(
        string="Category wise discount",
        help="To set the category wise discount limit.",
        config_parameter='workshop.category_wise_discount',default=True)
