# -*- coding: utf-8 -*-
from odoo import fields, models


class ResPartner(models.Model):
    '''inherited class for associated_products'''
    _inherit = 'res.partner'

    associated_product_ids = fields.Many2many('product.product',string='Associated Product')
