# -*- coding: utf-8 -*-
from odoo import api, models


class WorkshopJobOrderHistory(models.AbstractModel):
    _name = "report.workshop.report_job_order_history_document"
    _description = "Workshop Job Order History"

    @api.model
    def _get_report_values(self, docids, data=None):
        job_orders_ids= data.get('job_orders_ids')
        jobs = self.env['workshop.job.order'].browse(job_orders_ids).exists()
        return {
            'doc_ids': job_orders_ids,
            'doc_model': 'workshop.job.order',
            'docs': jobs,
            'view_job_lines': data.get('view_job_lines')
        }
