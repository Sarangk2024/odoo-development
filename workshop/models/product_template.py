# -*- coding: utf-8 -*-
from odoo import fields,models,api


class ProductTemplate(models.Model):
    _inherit = 'product.template'


    spare_type = fields.Selection([
        ('genuine','Genuine'),
        ('oem_oes','OEM/OES'),
        ('after_market','After Market'),
    ],default='genuine')
