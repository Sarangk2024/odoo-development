# -*- coding: utf-8 -*-

from odoo import  models


class ProductTemplate(models.Model):
    '''inherited product template for sale order automation'''
    _inherit = 'product.template'

    def action_quotation_to_sale_order(self):
        '''quotation ot sale order confirm logic'''
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Sale Order Automation',
            'res_model': 'automate.sales.order',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_product_id': self.product_variant_id.id,
                'default_quantity': 1,
                'default_price': self.list_price
            }
        }
