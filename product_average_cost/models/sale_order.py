# -*- coding: utf-8 -*-
from odoo import models, api


class SaleOrder(models.Model):
    _inherit = "sale.order"

    @api.model_create_multi
    def create(self, vals_list):
        ''' create override to find avg cost logic'''
        purchase_order = self.env["sale.order"].search([])
        print('njjjjjjjjjj',purchase_order.order_line)
        for order_lines in purchase_order:
            for line in order_lines:
                print('fvdddddddddddd',line)
        return super().create(vals_list)