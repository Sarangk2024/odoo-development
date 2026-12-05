# -*- coding: utf-8 -*-
from  odoo import models, api
from odoo.exceptions import UserError


class ProjectTask(models.Model):
    _inherit = "project.task"

    @api.model_create_multi
    def create(self, vals_list):
        '''create method override to check the task limit'''
        print("ddddddddddddddd")
        for vals in vals_list:
            partner = self.env['res.users'].browse(vals.get('user_ids'))
            print('dssssssssss',partner)
            if partner.exists() and partner.action_check_limit():
                raise UserError("You Cannot Create New Task Max Limit Reached")
        return super().create(vals_list)
