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
        purchase_order_lines = [
            Command.create({'product_id': line.product_id.id})
            for line in self.invoice_line_ids]
        purchase_order = self.env['purchase.order'].create({
            'partner_id': self.partner_id.id,
            'order_line': purchase_order_lines,
        })
        print("po")
        purchase_order.button_confirm()
        line_match = self.env['purchase.bill.line.match'].search([
                ('purchase_order_id', '=', purchase_order.id)
                # ('partner_id', '=', self.partner_id.id)
             ])
        line_match.action_match_lines()
