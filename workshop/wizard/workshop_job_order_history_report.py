from odoo import fields, models


class WorkshopJobOrderHistory(models.TransientModel):
    _name = "workshop.job.order.history"
    _description = "Workshop Job order history report"
    _rec_name = "vehicle_id"

    period = fields.Selection([
        ('today', 'Today'),
        ('this_week', 'This Week'),
        ('this_month', 'This Month'),
        ('custom', 'Custom'),
    ])
    customer_id = fields.Many2one(comodel_name='res.partner', string="Customer",
                                  required=True)
    vehicle_id = fields.Many2one(comodel_name='vehicle.management',
                                 string="Vehicle", required=True,
                                 domain="[('owner_id', '=',customer_id )] if customer_id else []")
    view_job_lines = fields.Boolean(string="View Job Lines")
    company_id = fields.Many2one('res.company', string="Company",
                                 default=lambda self: self.env.user.company_id)

    def action_print(self):
        self.ensure_one()
        data = {

            'model_id': self.id,
            'customer_id': self.customer_id.id,
            'vehicle_id': self.vehicle_id.id
        }
        docids = self.env['workshop.job.order'].search([]).ids
        return self.env.ref(
            'module_name.action_report_vehicle_order').report_action(None, data=data)
