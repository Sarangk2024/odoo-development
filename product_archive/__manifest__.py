# -*- coding: utf-8 -*-
{
    'name': "product_archive",
    'summary': "Short (1 phrase/line) summary of the module's purpose",
    'description': """Long description of module's purpose""",
    'version': '20.0.0.0.1',
    'sequence': 1,
    'depends': ['base','product'],

    'data': [
        'security/ir.access.csv',

        # 'data/ir_cron_data.xml', if you need to archive product that is not sold in more than 90 days we can use this cron job

    ],
    'installable': True,
    'application': True
}
