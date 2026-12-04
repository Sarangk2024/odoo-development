# -*- coding: utf-8 -*-
{
    'name': "Simple_Production",
    'summary': "Simple tool for producing some products by consuming some other products",
    'description': """Simple tool for producing some products by consuming some other products""",
    'version': '20.0.0.0.1',
    'sequence':1,

    'depends': ['base', 'product', 'mail'],

    'data': [
        'security/ir.access.csv',

        'data/sequence_data.xml',

        'views/simple_production_bom_views.xml',
        'views/simple_production_views.xml',
        # 'views/product_template_views.xml',

        'views/simple_production_menu.xml',

    ],
    'installable': True,
    'application': True,
}
