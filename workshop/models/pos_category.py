# -*- coding: utf-8 -*-
from odoo import api,fields,models
from odoo.exceptions import UserError


class PosCategory(models.Model):
    _inherit = 'pos.category'

    discount = fields.Float(string="Discount(%)", default=0)

    @api.onchange('discount')
    def onchange_discount(self):
        '''checking discount values condition'''
        if self.discount < 0 or self.discount > 100:
            raise UserError("Enter a valid Discount Value")

    @api.model
    def _load_pos_data_fields(self, config_id):
        '''added the discount to the pos frontend'''
        fields = super()._load_pos_data_fields(config_id)
        fields.append('discount')
        return fields