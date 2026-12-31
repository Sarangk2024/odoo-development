# -*- coding: utf-8 -*-
from odoo import fields, models, api


class ResConfigSettings(models.TransientModel):
    '''Inheriting res.config.settings to add a new field for category wise discount '''
    _inherit = "res.config.settings"

    category_wise_discount = fields.Boolean(
        string="Category wise discount",
        help="To set the category wise discount limit.",
        config_parameter='workshop.category_wise_discount',default=True)


class PosSession(models.Model):
    _inherit = 'pos.session'

    def _pos_ui_models_to_load(self):
        result = super()._pos_ui_models_to_load()
        return result

    def _loader_params_pos_config(self):
        result = super()._loader_params_pos_config()
        return result

    def _pos_data_process(self, loaded_data):
        super()._pos_data_process(loaded_data)
        param_value = self.env['ir.config_parameter'].sudo().get_param('workshop.category_wise_discount')
        loaded_data['pos.config']['category_wise_discount'] = param_value