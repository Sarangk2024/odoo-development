# -*- coding: utf-8 -*-
from odoo import  models, fields


class ProductTemplate(models.Model):
    '''inherited product template for sale order automation'''
    _inherit = 'product.template'

    bom_count = fields.Integer(string="Bom Count", compute='_compute_bom_count')
    bom_ids = fields.One2many('simple.production.bom','bom_id',string='Bom')

    def _compute_bom_count(self):
        '''finding customer's appointment count'''
        for record in self:
            record.bom_count = len(record.bom_ids)

    def action_view_bom(self):
        '''showing bill of material for the '''
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Bom View',
            'res_model': 'simple.product.bom',
            'view_mode': 'list,form',
            'domain': []
        }
