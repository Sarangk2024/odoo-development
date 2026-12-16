# -*- coding: utf-8 -*-
{
    'name': "associated_products",
    'summary': "Short (1 phrase/line) summary of the module's purpose",
    'description': """
Long description of module's purpose
    """,
    'version': '20.0.0.0.1',
    'sequence': 1,
    'depends': ['base', 'product','sale'],

    'data': [
        'security/ir.access.csv',

        'views/res_partner_views.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': True
}
