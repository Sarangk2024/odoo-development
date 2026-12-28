# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo.fields import Command


class SaleOrder(models.Model):
    '''inherited sale order'''
    _inherit = 'sale.order'

    associated_product = fields.Boolean(string='Associated Product',default=False)

    def remove_associated_product(self, associated_product_ids):
        '''remove associated product related to the customer'''
        for product in associated_product_ids:
            order_lines = self.mapped(lambda line: line.order_line.filtered(
                lambda i: i.product_id.id == product.id))
            for line in order_lines:
                self.update({'order_line': [Command.unlink(line.id)]})

    @api.onchange('partner_id')
    def _onchange_partner_idd(self):
        '''when changing customer'''
        self.associated_product = False
        previous_partner_id = self._origin.partner_id
        self.remove_associated_product(previous_partner_id)

    @api.onchange('associated_product')
    def _onchange_associated_product(self):
        '''finding associated product related to the customer'''
        existing_products = self.order_line.mapped('product_id')
        lines = []
        if self.associated_product and self.partner_id:
            for product in self.partner_id.associated_product_ids:
                if product not in existing_products:
                    lines.append(Command.create({
                        'product_id': product.id,
                        'product_uom_qty': 1.0,
                    }))
            self.order_line = lines
        else:
            self.remove_associated_product(self.partner_id.associated_product_ids)
