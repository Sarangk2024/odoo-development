# -*- coding: utf-8 -*-
from odoo import  models


class ProductTemplate(models.Model):
    '''inherited product template for sale order automation'''
    _inherit = 'product.template'

    def action_view_bom(self):
        '''showing bill of material for the '''
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Bom View',
            'res_model': 'simple.product.bom',
            'view_mode': 'list,form',
            'domain': [('customer_id', '=', self.id)]
        }
