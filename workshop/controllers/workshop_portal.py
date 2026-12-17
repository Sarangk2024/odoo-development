# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal, \
    pager as portal_pager


class WorkshopPortal(CustomerPortal):
    '''Adding workshop job order card in customer portal '''

    @http.route(['/my/workshop', '/my/workshop/page/<int:page>'], type='http',
                auth='user', methods=['GET'], website=True)
    def workshop_details(self, page=1, sortby='id', **kwargs):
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
    def pworkshop_order_page(self, id, **kw):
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
                                  'job_types':job_type,
                                  'bay_names': bay_name
                              })

    @http.route(["/my/workshop/submit/"], type="http", auth="user",
                methods=['POST'], website=True,csrf=True)
    def submit_work_order(self,customer_id=None,vehicle_id=None,mechanic_ids=None ,job_type_id=None,bay_id=None,**post):
        # customer = request.env['res.partner'].sudo().browse(
        #     int(customer_id)).exists() if customer_id else False
        print('qqqqqqqqqqqqqq',post.get('name'))
        print('wwwwwwwwwww',post.get('customer_id'))

        # if post.get('name') or post.get('vehicle') or post.get(
        #         'job_type') or post.get('job_date'):
        #     request.env['workshop.job.order'].sudo().create({
        #         'customer_id': post.get('customer',''),
        #         'vehicle_id': post.get('vehicle',''),
        #         'mechanic_ids': post.get('mechanics', ''),
        #         'job_type_id': post.get('job_type', ''),
        #         'bay_id': post.get('bay',''),
        #         'job_date': post.get('job_date'),
        #     })
        # else:
        #     return request.redirect('/my/workshop')

    @http.route(["/my/appointment/create/"], type="http", auth="user",
                methods=['GET'],
                website=True)
    def register_appointment(self, **kwargs):
        return "new appointment"




        @http.route('/website/customer/submit', type='http', auth='public',
                    website=True, methods=['POST'], csrf=True)
        def customer_select_submit(self, partner_id=None, **kwargs):
            partner = request.env['res.partner'].sudo().browse(
                int(partner_id)).exists() if partner_id else False
            # Use `partner` on your target record (e.g., lead, ticket, or custom model)
            return request.render('your_module.customer_select_thanks', {
                'partner': partner,
            })

