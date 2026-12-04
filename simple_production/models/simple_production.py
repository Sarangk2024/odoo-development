# -*- coding: utf-8 -*-
from odoo import fields, models, api


class SimpleProduction(models.Model):
    '''managing manufacture order'''
    _name = 'simple.production'
    _description = 'Simple Production'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Serial Number', default='New',readonly=True, copy=False)
    product_id = fields.Many2one('product.product', string='Product')
    bom_id = fields.Many2one('simple.production.bom', string='BOM',domain="[('product_id','=',product_id)] if product_id else []")
    product_quantity = fields.Integer(string='Quantity',default=1)
    schedule_date = fields.Date(string='Scheduled Date',
                                default=fields.Date.today())
    company_id = fields.Many2one('res.company',string='Company',default=lambda self: self.env.company)
    status = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')
    ], default='draft', string='Status')
    responsible_person_id = fields.Many2one('res.users',
                                            string='Responsible Person',
                                            default=lambda
                                                self: self.env.user.id)
    order_lines = fields.One2many('simple.production.order.line',
                                  'production_id', string='Order Lines')

    @api.onchange('product_id')
    def _onchange_product_id(self):
        '''setting bom_id and product_id when user select product'''
        bom = self.env['simple.production.bom'].search([('product_id','=',self.product_id)], limit=1)
        self.bom_id = bom.id
        self.order_lines = bom.component_ids

    @api.onchange('bom_id')
    def _onchange_bom_id(self):
        '''setting product_id when user select bom_id'''
        product = self.env['simple.production.bom'].search([('id','=',self.bom_id.id)], limit=1)
        self.product_id = product.product_id

    @api.model_create_multi
    def create(self, vals_list):
        ''' custom sequence  generation logic'''
        for val in vals_list:
            if val.get('name', 'New') == 'New':
                val['name'] = self.env['ir.sequence'].next_by_code(
                    'simple.production') or 'New'
            return super().create(val)

    def action_confirm(self):
        '''cofirm button action'''
        self.status = 'confirmed'

    def action_produce(self):
        '''done button action'''
        product = self.env['product.product'].browse(self.product_id.id)
        product.qty_available += self.product_quantity
        for line in self.order_lines:
            product = self.env['product.product'].browse(line.product_id.id)
            product.qty_available -= line.quantity
        self.status = 'done'

    def action_cancel(self):
        '''cancel button action'''
        self.status = 'cancel'

    def action_reset_to_draft(self):
        '''managing reset to draft action'''
        self.status = 'draft'

    def change_product_qty(self):
        self.env['stock.change.product.qty'].create({
            'product_id': self.product.id,
            'new_quantity': self.product_quantity,
        }).change_product_qty()



































# @api.onchange('product_id')
#     def _onchange_product_id(self):
#         if self.env.context.get('skip_bom_change'):
#             return
#         bom = self.env['simple.production.bom'].search([('product_id','=',self.product_id)], limit=1)
#         self.bom_id = bom.id
#         self.with_context(skip_product_onchnage=True).order_lines = bom.component_ids
#
#     @api.onchange('bom_id')
#     def _onchange_bom_id(self):
#         if self.env.context.get('skip_product_onchange'):
#             return
#         product = self.env['simple.production.bom'].search([('id','=',self.bom_id.id)], limit=1)
#         self.product_id = product.product_id