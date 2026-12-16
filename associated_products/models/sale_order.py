# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo.fields import Command



class SaleOrder(models.Model):
    _inherit = 'sale.order'

    associated_product = fields.Binary(string='Associated Product')

    @api.onchange('associated_product')
    def _onchange_associated_product(self):
        if self.associated_product and self.partner_id and self.partner_id.associated_product_ids:
            product = self.partner_id.associated_product_ids
            existing_line = self.order_line.filtered(
                lambda l: l.product_id == product)
            if not existing_line:
                self.order_line = [Command.create({
                    'product_id': product.id,
                    'product_uom_qty': 1.0,
                })]
