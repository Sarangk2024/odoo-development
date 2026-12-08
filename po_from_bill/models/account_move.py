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
        if self.move_type != 'in_invoice':
            raise UserError("Its Not a vendor bill")
        if self.state != 'draft':
            raise UserError('Only draft bill is allowed')
        if self.line_ids.filtered('purchase_line_id'):
            raise UserError("Po Already Linked")
        purchase_order_lines = [
            Command.create({'product_id': line.product_id.id})
            for line in self.invoice_line_ids]
        print(purchase_order_lines)
        purchase_order = self.env['purchase.order'].create({
            'partner_id': self.partner_id.id,
            # 'order_line': purchase_order_lines,
            'origin':self.name,
        })
        print(purchase_order)
        for bill_lines in self.invoice_line_ids:
            if not bill_lines.product_id:
                continue
            purchase_order_lines = self.env['purchase.order.line'].create({
                'invoice_lines': bill_lines,
                'product_id':bill_lines.product_id.id,
                'name': bill_lines.name,
                'order_id': purchase_order.id,
                'date':fields.Date.today(),
                'product_qty':1,
                'price_unit':10,
            })
            bill_lines.purchase_line_id = purchase_order_lines.id
            print(purchase_order_lines)

        # purchase_order.button_confirm()
        # line_match = self.env['purchase.bill.line.match'].search([])
        # line_match.action_match_lines()
