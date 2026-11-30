from odoo import fields, models
from odoo.fields import Command


class AutomateSalesOrder(models.TransientModel):
    _name = 'automate.sales.order'

    product_id = fields.Many2one('product.product',string='Product Name',required=True,readonly=True)
    customer_id = fields.Many2one('res.partner', string='Customer')
    quantity = fields.Integer(string='Quantity',default=1)
    price = fields.Float(string='Price')

    def action_confirm(self):
        print('confirmmmmmmmmmmmmmmmmm')
        self.ensure_one()
        '''quotation creation logic for work order. getting the order line in an array and pass them'''
        sale_order = self.env['sale.order'].create({
            'partner_id': self.customer_id.id,
            'order_line': self.id,
        })
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Quotation',
            'res_model': 'sale.order',
            'view_mode': 'form',
            'target': 'current',
            'res_id': sale_order.id
        }

    def action_cancel(self):
        print('cancemmmmmmmmmmmmmmmmmm')