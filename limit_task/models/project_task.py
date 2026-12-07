# -*- coding: utf-8 -*-
from  odoo import models, api
from odoo.exceptions import UserError


class ProjectTask(models.Model):
    _inherit = "project.task"

    @api.model_create_multi
    def create(self, vals_list):
        '''create method override to check the task limit'''
        tasks = super().create(vals_list)
        for task in tasks:
            for user in task.user_ids:
                if user.action_check_limit():
                    raise UserError("You Cannot Create New Task Max Limit Reached")
        return tasks
