# -*- coding: utf-8 -*-
from odoo import fields, models, api


class PosConfig(models.Model):
    """pos.config model inherited"""
    _inherit = 'pos.config'

    workshop_category_wise_discount = fields.Boolean(
        string="Category wise discount",default=True)

    @api.model
    def _load_pos_data_fields(self, config_id):
        fields = super()._load_pos_data_fields(config_id)
        if fields:
            fields.append('workshop_category_wise_discount')
        return fields


class ResConfigSettings(models.TransientModel):
    """Inheriting res.config.settings to add a new field for category wise
    discount"""
    _inherit = "res.config.settings"

    pos_category_wise_discount = fields.Boolean(
        string="Pos Category wise discount",
        help="To set the category wise discount limit.",
        related="pos_config_id.workshop_category_wise_discount", readonly=False)
