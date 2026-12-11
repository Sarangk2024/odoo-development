# -*- coding: utf-8 -*-
from odoo import api, fields, models


class WorkshopJobOrderHistory(models.AbstractModel):
    _name = "workshop.report.workshop.job.order.history"
    _description = "Workshop Job Order History"

    @api.model
    def _get_report_values(self, docids, data=None):
        data = {}
        return {'data': data}















# @api.model
    # def _get_report_values(self, docids, data=None):
    #     wizard = self.env['workshop.job.order.history'].browse(docids).exists()
    #     print(wizard)
    #     wizard.ensure_one()
    #     domain = wizard.job_order_domain()
    #     job_orders = self.env['workshop.job.order'].search(domain,
    #                                                        order='job_date desc, id desc')
    #     return {
    #         'doc_ids': docids,
    #         'doc_model': 'workshop.job.order.history',
    #         'docs': wizard,
    #         'job_orders': job_orders,
    #         'view_job_lines': wizard.view_job_lines,
    #     }
