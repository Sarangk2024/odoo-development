# -*- coding: utf-8 -*-
{
    'name': 'Workshop',
    'version': '20.0.0.0.1',
    'summary': 'Workshop management ERP',
    'description': """Workshop management is a ERP software that centralise all 
                        the operations like service, repaires, etc.
                   """,
    'sequence': 1,
    'depends': [
        'base',
        'mail',
        'hr',
        'sale',
        'account',
        'base_automation',
        'calendar',
        'web',
        'portal',
        'website',
        'point_of_sale',
    ],

    'data': [
        'security/workshop_groups.xml',
        'security/ir.access.csv',

        'views/workshop_bay_views.xml',
        'views/vehicle_management_views.xml',
        'views/workshop_job_order_views.xml',
        'views/job_type_views.xml',
        'views/res_partner_views.xml',
        'views/sale_order_views.xml',
        'views/account_move_views.xml',
        'views/workshop_views_report.xml',
        'views/calendar_event_views.xml',
        'views/workshop_portal_template.xml',
        'views/appointment_portal_template.xml',
        'views/vehicle-management_portal.xml',
        'views/product_template_views.xml',
        'views/snippets/s_workshop_snippet.xml',
        'views/snippets/snippets.xml',
        'views/res_config_settings_views.xml',
        'views/pos_category_views.xml',

        'data/job_type_data.xml',
        'data/workshop_bay_data.xml',
        'data/sequence_data.xml',
        'data/workshop_work_done_mail_template.xml',
        'data/workshop_appointment_mail_template.xml',
        'data/workshop_appointment_reminder_template.xml',
        'data/workshop_job_order_delivery_reminder_template.xml',
        'data/ir_cron_data.xml',
        'data/workshop_server_action.xml',
        'data/workshop_portal_data.xml',

        'pos/workshop_receipt_pos.xml',

        'reports/report_job_order_history_pdf_template.xml',
        'reports/report_job_order_history.xml',

        'wizard/workshop_job_cancel_view.xml',
        'wizard/workshop_job_order_history_pdf_report_views.xml',

        'views/workshop_menu.xml',
        'views/workshop_portal_menu.xml',
    ],

    'assets': {
        'web.assets_backend': [
            'workshop/static/src/js/action_workshop_job_order_xlsx_report.js',
        ],
        'web.assets_frontend': [
            'workshop/static/src/xml/s_workshop_dynamic_snippet.xml',

            'workshop/static/src/js/workshop_job_order_portal.js',
            'workshop/static/src/js/workshop_top_vehicle.js',

            'workshop/static/src/scss/workshop_portal_template.scss',
        ],
        'point_of_sale._assets_pos': [
            'workshop/static/src/xml/workshop_pos.xml',

            'workshop/static/src/scss/workshop_pos.scss',

            'workshop/static/src/js/workshop_pos_category_discount.js',

        ],
    },

    'installable': True,
    'application': True,
}
