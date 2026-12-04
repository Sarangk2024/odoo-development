# -*- coding: utf-8 -*-
from odoo import fields, models, api


class SimpleProduction(models.Model):
    _name = 'simple.production'
    _description = 'Simple Production'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Serial Number', default='New')
    product_id = fields.Many2one('product.product', string='Product')
    bom_id = fields.Many2one('simple.production.bom', string='BOM')
    product_quantity = fields.Integer(string='Quantity',default=1)
    schedule_date = fields.Date(string='Scheduled Date',
                                default=fields.Date.today())
    company_id = fields.Many2one('res.company',string='Company',default=lambda self: self.env.company)
    status = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'),
        ('done', 'Done')
    ], default='draft', string='Status')
    responsible_person_id = fields.Many2one('res.users',
                                            string='Responsible Person',
                                            default=lambda
                                                self: self.env.user.id)
    order_lines = fields.One2many('simple.production.order.line',
                                  'production_id', string='Order Lines')

    @api.onchange('product_id')
    def _onchange_product_id(self):
        bom = self.env['simple.production.bom'].search([('product_id','=',self.product_id)], limit=1)
        self.bom_id = bom.id
        self.order_lines = bom.component_ids

    @api.onchange('bom_id')
    def _onchange_bom_id(self):
        product = self.env['simple.production.bom'].search([('id','=',self.bom_id.id)], limit=1)
        self.product_id = product.product_id

    def action_confirm(self):
        pass
