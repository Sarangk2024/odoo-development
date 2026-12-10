# -*- coding: utf-8 -*-
from odoo import models, api


class SaleOrder(models.Model):
    '''sale order model for finding the avg cost for a product  '''
    _inherit = "purchase.order"

    def action_rfq_send(self):
        '''overriding the confirm button action to find the avg cost basd on the previous sale order '''

        sale = super().action_rfq_send()
        for order in self:
            products = order.order_line.mapped('product_id')
            for product in products:
                lines = self.env['purchase.order.line'].search([('product_id', 'in', product.id)])
                total_cost = 0
                total_quantity = 0
                for line in lines:
                    total_cost += line.price_unit * line.product_qty
                    total_quantity += line.product_qty
                if total_quantity > 0:
                    product.standard_price = total_cost/total_quantity
        return sale
