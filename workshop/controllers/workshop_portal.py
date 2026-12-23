# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
from odoo.fields import Command
from odoo.addons.portal.controllers.portal import CustomerPortal, \
    pager as portal_pager


class WorkshopPortal(CustomerPortal):
    '''Adding workshop job order card in customer portal '''
    @http.route(['/my/workshop', '/my/workshop/page/<int:page>'], type='http',
                auth='user', methods=['GET'], website=True)
    def workshop_page(self, page=1, sortby='id'):
        '''For showing the work order details in the customer portal list view controller'''
        domain = []
        if not request.env.user.has_group('workshop.group_workshop_manager'):
            domain.append(('customer_id', '=', request.env.user.partner_id.id))
        work_order_count = request.env['workshop.job.order'].sudo().search_count(domain)
        pager = portal_pager(
            url="/my/workshop",
            page=page,
            step=5,
            total=work_order_count,
            url_args={'sortby': sortby},
        )
        searchbar_sortings = {
            'id': {'label': 'ID', 'order': 'id'},
            'job_date': {'label': 'Date', 'order': 'job_date'},
            'state': {'label': 'Status', 'order': 'state'},
        }
        sort_order = searchbar_sortings[sortby]['order']

        domain = []
        if not request.env.user.has_group('workshop.group_workshop_manager'):
            domain.append(('customer_id', '=', request.env.user.partner_id.id))
        work_orders = request.env['workshop.job.order'].sudo().search(
            domain,limit=5,offset=pager['offset'],order=sort_order)
        return request.render('workshop.workshop_details_page',
                              {
                                  'workorders': work_orders,
                                  'page_name': 'Workshop',
                                  'pager': pager,
                                  'sortby': sortby,
                                  'searchbar_sortings': searchbar_sortings,
                              })

    @http.route(["/my/workshop/<int:id>"], type="http", auth="user",
                methods=['GET'], website=True)
    def workshop_order_details_page(self, id):
        '''detailed work order detailes pagecontroller '''

        work_details = request.env['workshop.job.order'].sudo().browse(
            int(id)).exists()
        if not request.env.user.has_group('workshop.group_workshop_manager'):
            work_details = work_details.filtered(
                lambda u: u.customer_id == request.env.user.partner_id)
        if not work_details:
            return request.not_found()
        lines = work_details.job_order_line_ids

        return request.render('workshop.workshop_work_order_details_page',
                              {
                                  'workdetails': work_details,
                                  'page_name': 'Workshop_details',
                                  'lines': lines,
                              })

    @http.route(["/my/workshop/create/"], type="http", auth="user",
                methods=['GET'], website=True)
    def register_work_order(self):
        '''New Work Order create logic'''
        customer = request.env['res.partner'].sudo().search([])
        vehicle = request.env['vehicle.management'].sudo().search([])
        mechanic = request.env['hr.employee'].sudo().search([])
        job_type = request.env['job.type'].sudo().search([])
        bay_name = request.env['workshop.bay'].sudo().search([])
        return request.render('workshop.work_order_form_template',
                              {
                                  'page_name': 'work_order_create',
                                  'customers': customer,
                                  'vehicles': vehicle,
                                  'mechanics': mechanic,
                                  'job_types': job_type,
                                  'bay_names': bay_name
                              })

    @http.route(["/my/workshop/submit/"], type="http", auth="user",
                methods=['POST'], website=True, csrf=True)
    def submit_work_order(self, **kwargs):
        '''Submit Work Order Logic'''
        customer_id = kwargs.get('customer_name')
        vehicle_id = kwargs.get('vehicle_name')
        mechanic_ids = [int(m) for m in
            request.httprequest.form.getlist('mechanic_name') if m]
        job_type_id = kwargs.get('job_type_name')
        bay_id = kwargs.get('bay_name')

        if customer_id and vehicle_id and mechanic_ids and job_type_id and bay_id:
            customer = request.env['res.partner'].sudo().browse(int(customer_id))
            vehicle = request.env['vehicle.management'].sudo().browse(int(vehicle_id))
            job_type = request.env['job.type'].sudo().browse(int(job_type_id))
            bay_name = request.env['workshop.bay'].sudo().browse(int(bay_id))

            work_order = request.env['workshop.job.order'].sudo().create({
                'customer_id': customer.id,
                'vehicle_id': vehicle.id,
                'mechanic_ids': [Command.set(mechanic_ids)],
                'job_type_id': job_type.id,
                'bay_id': bay_name.id,
            })
            return request.redirect(
                f'/my/workshop/success?source=work_order&work_id={work_order.id}',
            )
        else:
            return request.redirect('/my/workshop')

    @http.route(["/my/workshop/success"], type="http", auth="user",
                methods=['GET'],website=True)
    def success_page(self,source=None, appointment_id=None,work_id=None):
        '''Success page rendering Logic'''
        return request.render('workshop.work_order_success_template',
                              {
                                  'page_name': 'submit_success',
                                  'source': source,
                                  'appointment_id':appointment_id,
                                  'work_id':work_id,
                              })

    @http.route(["/my/workshop/create/user/"], type="http", auth="user",
                methods=['GET'], website=True)
    def create_user(self):
        '''Create NEw User and Vehicle Logic'''
        return request.render('workshop.create_user_form_template')

    @http.route(["/my/workshop/create/user/submit/"], type="http", auth="user",
                methods=['POST'], website=True, csrf=True)
    def submit_create_user(self, **kwargs):
        '''Newly Created User and Vehicle Submit Logic'''
        customer_id = kwargs.get('customer')
        vehicle_id = kwargs.get('vehicle')
        vin = kwargs.get('vehicle_vin')
        if customer_id and vehicle_id:
            new_customer = request.env['res.partner'].sudo().create({
                'name': customer_id,
            })
            request.env['vehicle.management'].sudo().create({
                'license_plate': vehicle_id,
                'vin': vin,
                'owner_id': new_customer.id,
            })
            return request.redirect('/my/workshop/success?source=create_user')
        else:
            return request.redirect('/my/workshop')


    @http.route('/get_top_vehicle', auth='public', type='jsonrpc', website=True)
    def get_top_vehicle(self):
        """Get the top 3 most serviced vehicles for the website snippet."""
        grouped_data = request.env['workshop.job.order'].sudo()._read_group(
            domain=[('vehicle_id', '!=', False)],
            groupby=['vehicle_id'],
            aggregates=['__count'],
            order='__count DESC',
            limit=3,
        )
        print(grouped_data)
        vehicles = [
            {
                'id': vehicle.id,
                'name': vehicle.license_plate,
                'count': count,
            }
            for vehicle, count in grouped_data
        ]
        return {'vehicles': vehicles}
