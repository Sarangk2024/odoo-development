 # -*- coding: utf-8 -*-
from odoo import api, models


class WorkshopJobOrderHistory(models.AbstractModel):
    '''data from wizard model is passed to the xml template for reporting'''
    _name = "report.workshop.report_job_order_history_pdf_document"
    _description = "Workshop Job Order History"

    @api.model
    def _get_report_values(self, docids, data=None):
        '''making the data for reporting '''
        job_orders_ids = data.get('job_orders_ids', [])
        jobs = self.env['workshop.job.order'].browse(job_orders_ids).exists()
        grouped_jobs = []
        customer_groups = {}
        for job in jobs:
            customer_id = job.customer_id.id
            if customer_id not in customer_groups:
                customer_groups[customer_id] = {
                    'customer': job.customer_id.name,
                    'jobs': []
                }
                grouped_jobs.append(customer_groups[customer_id])
            customer_groups[customer_id]['jobs'].append(job)

        return {
            'doc_ids': jobs.ids,
            'doc_model': 'workshop.job.order',
            'docs': jobs,
            'grouped_jobs': grouped_jobs,
            'view_job_lines': data.get('view_job_lines'),
            'data': data,
        }
