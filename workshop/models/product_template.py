# -*- coding: utf-8 -*-
from odoo import fields, models, api


class ProductTemplate(models.Model):
    '''product template model'''
    _inherit = 'product.template'

    spare_type = fields.Selection([
        ('genuine', 'Genuine'),
        ('oem_oes', 'OEM/OES'),
        ('after_market', 'After Market')
    ])

    @api.model
    def _load_pos_data_fields(self, config):
        '''loads the field to the pos'''
        fields = super()._load_pos_data_fields(config)
        fields.append('spare_type')
        print(fields)
        return fields