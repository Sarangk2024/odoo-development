from odoo import fields, models, api


class EstatePropertyTag(models.Model):
    _name = 'estate.property.tag'
    _description = 'Estate Property Tag'
    _rec_name = 'tag_name'
    _order = 'tag_name'

    tag_name = fields.Char(string='Tag')
    sequence = fields.Integer(string='Sequence', default=1)
    color = fields.Integer(string='Colour')

    _tag_unique = models.Constraint(
        'unique(tag_name)', 'Tag should be unique'
    )



    #
    # def _prepare_home_portal_values(self, counters):
    #     values = super()._prepare_home_portal_values(counters)
    #     workorders = request.env['workshop.job.order'].sudo().search([
    #         ('customer_id', '=', request.env.user.partner_id.id)
    #     ])
    #     values['workorder'] = workorders
    #     return values //controllers