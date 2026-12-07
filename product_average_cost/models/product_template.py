# -*- coding: utf-8 -*-
from odoo import fields, models
from odoo.tools.misc import default_parser


class ProductProduct(models.Model):
    _inherit = "product.template"


    avg_cost = fields.Float(string="Average Cost", compute='_compute_avg_cost')

    def _compute_avg_cost(self):
        '''finding avg cost'''
        for i in self:
            print(i.id)
            purchase_order = self.env['purchase.order'].search([])
            for order in purchase_order:
                products = order.order_line.mapped('product_id')
                for product in products:
                    print(product.id)
                    if i.id not in [product.id]:
                        i.avg_cost = 0
                    else:
                        lines = self.env['purchase.order.line'].search(
                            [('product_id', 'in', product.id)])
                        total_cost = 0
                        total_quantity = 0
                        for line in lines:
                            total_cost += line.price_unit * line.product_qty
                            total_quantity += line.product_qty
                        if total_quantity > 0:
                            product.avg_cost = total_cost / total_quantity
                            print(product.avg_cost)
                        else:
                            product.avg_cost = line.price_unit
