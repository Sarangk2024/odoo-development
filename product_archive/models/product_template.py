# -*- coding: utf-8 -*-
from odoo import fields, models


class ProductTemplate(models.Model):
    '''inherited product template for archiving old product'''
    _inherit = "product.template"

    def _cron_action_product_archive(self):
        '''function for product archiving '''
        validity_date = fields.Date.subtract(fields.Date.today(), days=90)
        moves = self.env['stock.move'].search([
            ('state', '=', 'done'),
            ('date', '>=', validity_date),
            ('product_id.is_storable', '=', True)
        ])
        active_products = moves.mapped('product_id.product_tmpl_id')
        in_active_product = self.env['product.template'].search([
            ('active', '=', True),
            ('id', 'not in', active_products.ids),
            ('is_storable', '=', True)
        ])
        in_active_product.action_archive()
