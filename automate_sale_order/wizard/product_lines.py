# -*- coding: utf-8 -*-

from odoo import fields, models, api


class ProductLines(models.TransientModel):
    '''for getting product lines '''
    _name='product.lines'

    product_id=fields.Many2one('product.product','Product',required=True)
    order_lines = fields.Many2one('automate.sales.order.customer',required=True)
    quantity = fields.Integer(string='Quantity',required=True,default=1)
    price = fields.Float(string='Price')
    total = fields.Float(string='Total')

    @api.onchange('product_id')
    def _onchange_product_id(self):
        '''when adding new product it's price is automatically fetch'''
        self.price = self.product_id.lst_price

    @api.onchange('quantity','price')
    def _onchange_quantity(self):
        '''when adding new product it's price is automatically fetch'''
        self.total = self.product_id.lst_price * self.quantity
        self.total = self.price * self.quantity
