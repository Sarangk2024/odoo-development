# -*- coding: utf-8 -*-
{
    'name': "automatic_deadline",
    'summary': "Automaic deadline calculation for task stage based on the created date",
    'description': """Automaic deadline calculation for task stage based on the created date""",
    'version': '20.0.0.0.1',
    'sequence': 1,

    'depends': ['base', 'project'],

    'data': [
        'security/ir.access.csv',

        'data/project_server_action.xml',

        'views/project_task_type_views.xml',
    ],
    'installable': True,
    'application': True
}
