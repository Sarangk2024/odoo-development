# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ProductTemplate(models.Model):
    '''inherite product.template for adding new spare type filed'''
    _inherit = 'product.template'

    spare_type = fields.Selection([
        ('genuine', 'Genuine'),
        ('oem_oes', 'OEM/OES'),
        ('after_market', 'After Market'),
    ])

    @api.model
    def _load_pos_data_fields(self, config_id):
        '''added the spare type to the pos frontend'''
        fields = super()._load_pos_data_fields(config_id)
        fields.append('spare_type')
        return fields


class PosOrderLine(models.Model):
    '''pos.order.line for adding spare type filed from the product.template'''
    _inherit = 'pos.order.line'

    spare_type = fields.Selection(related='product_id.product_tmpl_id.spare_type',
        readonly=True)

    @api.model
    def _load_pos_data_fields(self, config_id):
        '''add the spare type to the pos frontend'''
        fields = super()._load_pos_data_fields(config_id)
        fields.append('spare_type')
        return fields
