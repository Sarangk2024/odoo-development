# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo.fields import Command


class SimpleProductionBom(models.Model):
    '''managing product bom'''
    _name = 'simple.production.bom'
    _description = 'Simple Production Bom'
    _rec_name = 'product_id'
    _inherit = ['mail.thread', 'mail.activity.mixin']


    product_id = fields.Many2one('product.product',string='Product')
    quantity = fields.Integer(string='Product Quantity',default=1)
    schedule_date = fields.Date(string='Scheduled Date',
                                default=fields.Date.today())
    company_id = fields.Many2one('res.company',string='Company',default=lambda self: self.env.company)
    component_ids = fields.One2many('simple.production.order.line','bom_production_id',string='Components')
    component_count = fields.Integer(string='Component',
                                       compute='_compute_component_count')
    bom_id = fields.Many2one('product.template',string='Bom')

    def _compute_component_count(self):
        '''finding customer's appointment count'''
        for record in self:
            record.component_count = len(record.component_ids)

    def action_view_components(self):
        '''To show the vehicle list view when user click the vehicle smart button'''
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Vehicles View',
            'res_model': 'simple.production.order.line',
            'view_mode': 'list,form',
            'domain': [('bom_production_id', '=', self.id)]
        }
