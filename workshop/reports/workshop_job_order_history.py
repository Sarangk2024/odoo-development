# -*- coding: utf-8 -*-
from odoo import api, models


class WorkshopJobOrderHistory(models.AbstractModel):
    _name = "report.workshop.report_job_order_history_document"
    _description = "Workshop Job Order History"

    @api.model
    def _get_report_values(self, docids, data=None):
        job_orders_ids = data.get('job_orders_ids', [])
        jobs = self.env['workshop.job.order'].browse(
            job_orders_ids
        ).exists()
        # groups_by_customer = {}
        # for job in jobs:
        #     customer_id = job.customer_id.id
        #     if customer_id not in groups_by_customer:
        #         groups_by_customer[customer_id] = {
        #             'customer': job.customer_id.name,
        #             'orders': [],
        #             'total': 0.0,
        #         }
        #     groups_by_customer[customer_id]['orders'].append(job)
        #     groups_by_customer[customer_id]['total'] += job.total_amount
        # customer_groups = list(groups_by_customer.values())
        return {
            'doc_ids': jobs.ids,
            'doc_model': 'workshop.job.order',
            'docs': jobs,
            'view_job_lines': data.get('view_job_lines'),
            'data': data,
            # 'customer_groups': customer_groups,
        }

# # -*- coding: utf-8 -*-
# from odoo import api, models
#
#
# class WorkshopJobOrderHistory(models.AbstractModel):
#     _name = "report.workshop.report_job_order_history_document"
#     _description = "Workshop Job Order History"
#
#     @api.model
#     def _get_report_values(self, docids, data=None):
#         job_orders_ids= data.get('job_orders_ids')
#         jobs = self.env['workshop.job.order'].browse(job_orders_ids).exists()
#         return {
#             'doc_ids': job_orders_ids,
#             'doc_model': 'workshop.job.order',
#             'docs': jobs,
#             'view_job_lines': data.get('view_job_lines')
#         }


