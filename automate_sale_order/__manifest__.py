# -*- coding: utf-8 -*-
{
    'name': 'Automate Sale Order',
    'version': '20.0.0.0.1',
    'summary': 'Automatic Sale Order On Button Click',
    'description': 'Automatic Sale Order On Button Click from quotations to sale order',
    'sequence': 1,
    'depends': ['base', 'product'],

    'data': [
        'security/ir.access.csv',

        'views/product_template_views.xml',
        'views/res_partner_views.xml',

        'wizard/automate_sale_order_views.xml',
        'wizard/automate_sale_order_customer_views.xml'
    ],

    'installable': True,
    'application': True
}
