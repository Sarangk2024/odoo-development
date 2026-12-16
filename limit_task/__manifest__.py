# -*- coding: utf-8 -*-
{
    'name': "limit_task",
    'summary': "Limit Task based on threshold value",
    'description': """Limit open task based on threshold value for the assignees.""",
    'author': "",
    'version': '20.0.0.0.1',
    'sequence': 1,
    'depends': [
        'base',
        'project'
    ],

    'data': [
        'security/ir.access.csv',

        'views/res_users_views.xml',
        'views/res_config_settings_views.xml',
    ],
    'installable': True,
    'application': True
}
