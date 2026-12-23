# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
from odoo import fields
from odoo.addons.portal.controllers.portal import CustomerPortal


class AppointmentPortal(CustomerPortal):
    '''Appointment Portal controller'''
    @http.route(["/my/appointment/"], type="http", auth="user", methods=['GET'],
                website=True)
    def appointment_page(self):
        '''Appointment page build logic'''
        appointments = request.env['calendar.event'].sudo().search([])
        return request.render('workshop.workshop_appointment_page',
                              {
                                  'appointments': appointments,
                                  'page_name': 'Workshop_appointment',
                              })

    @http.route(["/my/appointment/<int:id>"], type="http", auth="user",
                methods=['GET'], website=True)
    def appointment_details_page(self, id):
        '''detailed appointment  details page controller '''
        appointment_details = request.env['calendar.event'].sudo().browse(
            int(id)).exists()
        if not request.env.user.has_group('workshop.group_workshop_manager'):
            appointment_details = appointment_details.filtered(
                lambda u: u.customer_id == request.env.user.partner_id)
        if not appointment_details:
            return request.not_found()
        return request.render('workshop.workshop_appointment_details_page',
                              {
                                  'appointment': appointment_details,
                                  'page_name': 'appointment_details',
                              })

    @http.route(["/my/appointment/create"], type="http", auth="user",
                methods=['GET'], website=True)
    def register_appointment(self):
        '''New Appointment creation Logic'''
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
        '''Appointment Submit Logic'''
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
            return request.redirect(
                f'/my/workshop/success?source=appointment&appointment_id={appointment.id}')
        else:
            return request.redirect('/my/appointment')
