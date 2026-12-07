# -*- coding: utf-8 -*-
{
    'name': "limit_task",
    'summary': "Short (1 phrase/line) summary of the module's purpose",
    'description': """Long description of module's purpose""",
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
