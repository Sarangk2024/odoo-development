# -*- coding: utf-8 -*-
from odoo import fields, models, api


class ResUsers(models.Model):
    _inherit = "res.users"

    task_threshold = fields.Integer(string="Task Threshold",
                                    help="Max No of Open Task User Can be Assigned")

    def action_check_limit(self):
        '''checking if the user has reached the max no of task'''
        open_task = self.env['project.task'].search_count(
            [('user_ids', 'in', self.id), ('state', '!=', '1_done')])
        print(open_task)
        if open_task >= self.task_threshold:
            return True
        return False
