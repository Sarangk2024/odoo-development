# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo.exceptions import UserError


class SimpleProductionOrderLine(models.Model):
    '''managing components for the bom'''
    _name = 'simple.production.order.line'
    _description = 'Simple Production Order Line'
    _rec_name = 'product_id'

    product_id = fields.Many2one('product.product', string='Product Name',
                                 required=True)
    quantity = fields.Integer(string='Quantity', required=True, default=1)
    product_unit_price = fields.Float(string='Unit Price', required=True)
    production_id = fields.Many2one('simple.production', string='Production')
    bom_production_id = fields.Many2one('simple.production.bom', string='Bom')

    @api.onchange('product_id')
    def _onchange_product_id(self):
        '''Finding product unit price while updating product and line total'''
        self.product_unit_price = self.product_id.list_price
        if self.bom_production_id.product_id == self.product_id:
            raise UserError("Components cannot be same as Product")
