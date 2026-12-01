# -*- coding: utf-8 -*-

from odoo import fields, models, api
from odoo.fields import Command


class AutomateSalesOrderCustomer(models.TransientModel):
    '''wizard to manage creation of sale order from product page'''
    _name = 'automate.sales.order.customer'

    product_ids = fields.Many2many('product.product',string='',required=True)
    customer_id = fields.Many2one('res.partner', string='Customer',readonly=True)

    def action_confirm_customer(self):
        '''quotation creation logic for work order. getting the order line in an array and pass them'''
        self.ensure_one()
        order_line = [Command.create({
            'product_id': self.product_ids.id
        })]
        sale_order = self.env['sale.order'].search(
            [('partner_id', '=', self.customer_id.id),
             ('state', 'in', ['draft', 'send'])],limit=1)
        if sale_order:
            sale_order.write({
                'order_line':order_line
            })
        else:
            sale_order = self.env['sale.order'].create({
                'partner_id': self.customer_id.id,
                'order_line': order_line
            })
        sale_order.action_quotation_send()
        sale_order.action_confirm()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Quotation',
            'res_model': 'sale.order',
            'view_mode': 'form',
            'target': 'current',
            'res_id': sale_order.id
        }

    def action_cancel_customer(self):
        '''cancel button action on wizard'''
        pass

    @api.onchange('quantity','product_id')
    def onchange_price(self):
        '''calculate total for sale order'''
        self.total = self.quantity * self.price
