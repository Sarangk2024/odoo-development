# -*- coding: utf-8 -*-

from odoo import  models


class ResPartner(models.Model):
    '''wizard to create sale order'''
    _inherit = 'res.partner'

    def action_quotation_to_sale_order_customer(self):
        '''quotation ot sale order confirm logic'''
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Sale Order Automation',
            'res_model': 'automate.sales.order.customer',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_customer_id': self.id,
                'default_quantity': 1,
            }
        }
