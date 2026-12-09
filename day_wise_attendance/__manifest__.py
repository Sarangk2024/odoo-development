# -*- coding: utf-8 -*-
{
    'name': "day_wise_attendance",
    'summary': "day_wise_attendance",
    'description': """day_wise_attendance for absentees""",
    'version': '20.0.0.0.1',
    'sequence': 1,
    'depends': ['base','hr','hr_attendance'],

    'data': [
        'security/ir.access.csv',

        'data/ir_cron_data.xml',

        'views/hr_attendance_views.xml',

        'views/hr_attendance_menu.xml',
    ],
    'installable': True,
    'application': True
}
