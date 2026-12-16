# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'


    associated_product_ids = fields.One2many('product.product',string='Associated Product')