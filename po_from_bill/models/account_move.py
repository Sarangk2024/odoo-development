# -*- coding: utf-8 -*-
from odoo import models, fields
from odoo.exceptions import UserError
from odoo.fields import Command


class AccountMove(models.Model):
    '''inherited account move '''
    _inherit = "account.move"

    purchase_order_count = fields.Integer(
        compute="_compute_origin_po_count",
        string='Purchase Order Count2')

    def action_po_from_bill(self):
        '''Purchase order from drft bill logic'''
        self.ensure_one()
        if self.state != 'draft':
            raise UserError('Only draft bill is allowed')
        if self.invoice_line_ids.filtered('purchase_line_id'):
            raise UserError("Po Already Linked")
        purchase_order = self.env['purchase.order'].create({
            'partner_id': self.partner_id.id,
            'origin': self.name,
        })
        for bill_lines in self.invoice_line_ids:
            purchase_order_lines = self.env['purchase.order.line'].create({
                'invoice_lines': bill_lines,
                'product_id': bill_lines.product_id.id,
                'name': bill_lines.name,
                'order_id': purchase_order.id,
                'date_planned': fields.Date.today(),
                'product_qty': bill_lines.quantity,
                'price_unit': bill_lines.price_unit,
            })
            bill_lines.purchase_line_id = purchase_order_lines.id
        purchase_order.button_confirm()
