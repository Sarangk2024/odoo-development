# -*- coding: utf-8 -*-
from odoo import fields, models
from odoo.tools.misc import default_parser


class ProductProduct(models.Model):
    _inherit = "product.template"

    avg_cost = fields.Float(string="Average Cost", compute='_compute_avg_cost')

    def _compute_avg_cost(self):
        '''finding avg cost'''
        for product in self:
            lines = self.env['purchase.order.line'].search([('product_id', 'in', product.id),('state','=','purchase')])
            if not lines:
                product.avg_cost = 0
            else:
                total_cost = sum(lines.mapped('price_unit'))
                total_quantity = sum(lines.mapped('product_qty'))
                if total_quantity > 0:
                    product.avg_cost = total_cost / total_quantity
                else:
                    product.avg_cost = 0
