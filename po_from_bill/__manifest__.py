# -*- coding: utf-8 -*-
{
    'name': "po_from_bill",
    'summary': "Short (1 phrase/line) summary of the module's purpose",
    'description': """Long description of module's purpose""",
    'version': '20.0.0.0.1',
    'sequence': 1,

    'depends': [
        'base',
        'account'
    ],

    'data': [
        'security/ir.access.csv',

        'views/account_move_views.xml',
    ],
    'installable': True,
    'application': True

}
