from odoo import fields, models

class ProductTemplate(models.Model):
    '''inherited product template for sale order automation'''
    _inherit = 'product.template'

    product_id = fields.Many2one('product.product',string='Product')

    def action_quotation_to_sale_order(self):
        '''quotation ot sale order confirm logic'''
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Workshop Job Cancel',
            'res_model': 'automate.sales.order',
            'view_mode': 'form',
            'view_type': 'form',
            'target': 'new',
            'context': {
                'default_product_id': self.id,
                'default_quantity': 1,
                'default_price': self.list_price
            }
        }