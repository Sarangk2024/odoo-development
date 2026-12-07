# -*- coding: utf-8 -*-
{
    'name': "employee_transfer",
    'summary': "employee transfer",
    'description': """employee transfer erp""",
    'version': '20.0.0.0.1',
    'sequence': 1,

    'depends': ['base', 'hr'],

    'data': [
        'security/ir.access.csv',

        'views/employee_transfer_views.xml',
        'views/hr_employee_views.xml',

        'data/sequence_data.xml',

        'views/employee_transfer_menu.xml'
    ],

    'installable': True,
    'application': True,
}
# -*- coding: utf-8 -*-

