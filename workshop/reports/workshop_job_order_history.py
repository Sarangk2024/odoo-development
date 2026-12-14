# -*- coding: utf-8 -*-
from odoo import api, models


class WorkshopJobOrderHistory(models.AbstractModel):
    '''Abstract model for reporting workshop job order history'''
    _name = "report.workshop.report_job_order_history_document"
    _description = "Workshop Job Order History"

    # @api.model
    # def _get_report_values(self, docids, data=None):
    #     '''passing data from wizard to template'''
    #     job_orders_ids = data.get('job_orders_ids', [])
    #     jobs = self.env['workshop.job.order'].browse(job_orders_ids).exists()
    #     return {
    #         'doc_ids': jobs.ids,
    #         'doc_model': 'workshop.job.order',
    #         'docs': jobs,
    #         'view_job_lines': data.get('view_job_lines'),
    #         'data': data,
    #     }
    @api.model
    def _get_report_values(self, docids, data=None):
        '''passing data from wizard to template'''
        job_orders_ids = data.get('jobs[job]', [])
        jobs = self.env['workshop.job.order'].browse(job_orders_ids).exists()
        print(jobs)
        return {
            'doc_ids': jobs.ids,
            'doc_model': 'workshop.job.order',
            'docs': data.get('jobs[job]', []),
            'view_job_lines': data.get('view_job_lines'),
            'data': data,
        }

