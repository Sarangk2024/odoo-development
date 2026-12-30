from odoo import api, fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    spare_type = fields.Selection([
        ('genuine', 'Genuine'),
        ('oem_oes', 'OEM/OES'),
        ('after_market', 'After Market'),
    ])

    @api.model
    def _load_pos_data_fields(self, config_id):
        fields = super()._load_pos_data_fields(config_id)
        fields.append('spare_type')
        return fields


class PosOrderLine(models.Model):
    _inherit = 'pos.order.line'

    spare_type = fields.Selection(
        related='product_id.product_tmpl_id.spare_type',
        readonly=True,
    )

    @api.model
    def _load_pos_data_fields(self, config_id):
        fields = super()._load_pos_data_fields(config_id)
        fields.append('spare_type')
        return fields


# # -*- coding: utf-8 -*-
# from odoo import fields, models, api
#
#
# class ProductTemplate(models.Model):
#     '''product template model'''
#     _inherit = 'product.template'
#
#     spare_type = fields.Selection([
#         ('genuine', 'Genuine'),
#         ('oem_oes', 'OEM/OES'),
#         ('after_market', 'After Market')
#     ])
#
#     @api.model
#     def _load_pos_data_fields(self, config):
#         '''loads the field to the pos'''
#         fields = super()._load_pos_data_fields(config)
#         fields.append('spare_type')
#         return fields
#
