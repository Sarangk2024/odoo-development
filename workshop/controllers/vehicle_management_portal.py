# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal


class VehiclePortal(CustomerPortal):
    '''vehicle details portal '''

    @http.route('/get_top_vehicle', auth='user', type='jsonrpc', website=True)
    def get_top_vehicle(self):
        """Get the top 3 most serviced vehicles for the website snippet."""
        grouped_data = request.env['workshop.job.order'].sudo()._read_group(
            domain=[('vehicle_id', '!=', False)],
            groupby=['vehicle_id'],
            aggregates=['__count'],
            order='__count DESC',
            # limit=3,
        )
        vehicles = [
            {
                'id': vehicle.id,
                'name': vehicle.license_plate,
                'count': count,
                'odometer': vehicle.odometer,
                'image_url': f'/web/image/vehicle.management/'
                             f'{vehicle.id}/image_id' if vehicle.image_id
                else '',
            }
            for vehicle, count in grouped_data
        ]
        return {'vehicles': vehicles}

    @http.route(
        '/workshop/vehicle/<int:id>', type='http', auth='user',
        methods=['GET'], website=True,
    )
    def vehicle_detail(self, id):
        """Render the full details page for a specific vehicle."""
        vehicle = request.env['vehicle.management'].sudo().browse(id)
        return request.render(
            'workshop.workshop_vehicle_details_page',
            {
                'vehicles': vehicle,
                'page_name': 'Vehicle_details',
            },
        )
