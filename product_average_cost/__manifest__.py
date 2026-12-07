# -*- coding: utf-8 -*-

{
    'name': "product_average_cost",
    'summary': "Short (1 phrase/line) summary of the module's purpose",
    'description': """Long description of module's purpose""",
    'version': '20.0.0.0.1',
    'sequence': 1,
    'depends': [
        'base',
        'purchase',
        'product',
    ],

    'data': [
        'security/ir.access.csv',
        'views/product_product_views.xml',
    ],
    'installable': True,
    'application': True
}
