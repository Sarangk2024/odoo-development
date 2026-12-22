# -*- coding: utf-8 -*-
from datetime import timedelta


from odoo import http
from odoo.http import request
from odoo import fields
from odoo.fields import Command
from odoo.addons.portal.controllers.portal import CustomerPortal, \
    pager as portal_pager


class WorkshopPortal(CustomerPortal):
    '''Adding workshop job order card in customer portal '''

    @http.route(['/my/workshop', '/my/workshop/page/<int:page>'], type='http',
                auth='user', methods=['GET'], website=True)
    def workshop_page(self, page=1, sortby='id', **kwargs):
        '''For showing the work order details in the customer portal list view controller'''
        if request.env.user.has_group(
                "workshop.group_workshop_manager"):
            work_order_count = request.env[
                'workshop.job.order'].sudo().search_count([])
        else:
            work_order_count = request.env[
                'workshop.job.order'].sudo().search_count(
                [('customer_id', '=', request.env.user.partner_id.id)])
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
        if request.env.user.has_group(
                "workshop.group_workshop_manager"):
            work_orders = request.env['workshop.job.order'].sudo().search([],
                                                                          limit=5,
                                                                          offset=
                                                                          pager[
                                                                              'offset'],
                                                                          order=sort_order)
        else:
            work_orders = request.env['workshop.job.order'].sudo().search(
                [('customer_id', '=', request.env.user.partner_id.id)], limit=2,
                offset=pager['offset'], order=sort_order)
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
    def workshop_order_details_page(self, id, **kw):
        '''detailed work order detailes pagecontroller '''

        if request.env.user.has_group(
                "workshop.group_workshop_manager"):
            work_details = request.env['workshop.job.order'].sudo().search(
                [('id', '=', id)])
        else:
            work_details = request.env['workshop.job.order'].sudo().search(
                [('id', '=', id),
                 ('customer_id', '=', request.env.user.partner_id.id)])
        if not work_details:
            return request.not_found()
        lines = work_details.job_order_line_ids

        return request.render('workshop.workshop_work_order_details_page',
                              {
                                  'workdetails': work_details,
                                  'page_name': 'Workshop_details',
                                  'lines': lines,
                              })

    @http.route(["/my/appointment/"], type="http", auth="user", methods=['GET'],
                website=True)
    def appointment_page(self, **kwargs):
        appointments = request.env['calendar.event'].sudo().search([])
        return request.render('workshop.workshop_appointment_page',
                              {
                                  'appointments': appointments,
                                  'page_name': 'Workshop_appointment',
                              })

    @http.route(["/my/appointment/<int:id>"], type="http", auth="user",
                methods=['GET'], website=True)
    def appointment_details_page(self, id, **kw):
        '''detailed work order detailes pagecontroller '''
        if request.env.user.has_group(
                "workshop.group_workshop_manager"):
            appointment_details = request.env['calendar.event'].sudo().search(
                [('id', '=', id)])
        else:
            appointment_details = request.env['calendar.event'].sudo().search(
                [('id', '=', id),
                 ('customer_id', '=', request.env.user.partner_id.id)])
        if not appointment_details:
            return request.not_found()

        return request.render('workshop.workshop_appointment_details_page',
                              {
                                  'appointment': appointment_details,
                                  'page_name': 'appointment_details',
                              })

    @http.route(["/my/appointment/create"], type="http", auth="user",
                methods=['GET'],website=True)
    def register_appointment(self, **kwargs):
        customer = request.env['res.partner'].sudo().search([])
        vehicle = request.env['vehicle.management'].sudo().search([])
        job_type = request.env['job.type'].sudo().search([])

        return request.render(
            'workshop.workshop_appointment_registration_template',
            {
                'page_name': 'Workshop_appointment',
                'customers': customer,
                'vehicles': vehicle,
                'job_types': job_type,
            })

    @http.route(["/my/appointment/submit/"], type="http", auth="user",
                methods=['POST'], website=True, csrf=True)
    def submit_appointment(self, **kwargs):
        customer_id = kwargs.get('customer_name')
        vehicle_id = kwargs.get('vehicle_name')
        job_type_id = kwargs.get('job_type_name')
        job_date_start = kwargs.get('appointment_date_start')
        job_date_end = kwargs.get('appointment_date_end')

        if customer_id and vehicle_id and job_type_id and job_date_start and job_date_end:
            customer = request.env['res.partner'].sudo().browse(
                int(customer_id))
            vehicle = request.env['vehicle.management'].sudo().browse(
                int(vehicle_id))
            job_type = request.env['job.type'].sudo().browse(int(job_type_id))

            appointment = request.env['calendar.event'].sudo().create({
                'name': kwargs.get('subject'),
                'customer_id': customer.id,
                'vehicle_id': vehicle.id,
                'job_type_id': job_type.id,
                'start': fields.Date.from_string(job_date_start),
                'stop_date': fields.Date.from_string(job_date_end),
            })
            return request.redirect(f'/my/workshop/success?source=appointment&appointment_id={appointment.id}')
        else:
            return request.redirect('/my/appointment')

    @http.route(["/my/workshop/create/"], type="http", auth="user",
                methods=['GET'], website=True)
    def register_work_order(self, **kwargs):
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
        customer_id = kwargs.get('customer_name')
        vehicle_id = kwargs.get('vehicle_name')
        mechanic_ids = kwargs.get('mechanic_name')
        job_type_id = kwargs.get('job_type_name')
        bay_id = kwargs.get('bay_name')

        if customer_id and vehicle_id and mechanic_ids and job_type_id and bay_id:
            customer = request.env['res.partner'].sudo().browse(
                int(customer_id))
            vehicle = request.env['vehicle.management'].sudo().browse(
                int(vehicle_id))
            mechanic = request.env['hr.employee'].sudo().browse(
                int(mechanic_ids))
            job_type = request.env['job.type'].sudo().browse(int(job_type_id))
            bay_name = request.env['workshop.bay'].sudo().browse(int(bay_id))

            work_order = request.env['workshop.job.order'].sudo().create({
                'customer_id': customer.id,
                'vehicle_id': vehicle.id,
                'mechanic_ids': [Command.set([mechanic.id])],
                'job_type_id': job_type.id,
                'bay_id': bay_name.id,
            })
            return request.redirect(f'/my/workshop/success?source=work_order&work_id={work_order.id}')
        else:
            return request.redirect('/my/workshop')

    @http.route(["/my/workshop/success"], type="http", auth="user",
                methods=['GET'],website=True)
    def success_page(self,source=None, appointment_id=None,work_id=None,**kwargs):
        return request.render('workshop.work_order_success_template',
                              {
                                  'page_name': 'submit_success',
                                  'source': source,
                                  'appointment_id':appointment_id,
                                  'work_id':work_id,
                              })

    @http.route(["/my/workshop/create/user/"], type="http", auth="user",
                methods=['GET'], website=True)
    def create_user(self, **kwargs):
        return request.render('workshop.create_user_form_template')

    @http.route(["/my/workshop/create/user/submit/"], type="http", auth="user",
                methods=['POST'], website=True, csrf=True)
    def submit_create_user(self, **kwargs):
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

