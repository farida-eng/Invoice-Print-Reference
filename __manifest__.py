# -*- coding: utf-8 -*-
{
    'name': 'Invoice Print Reference',
    'version': '1.0',
    'summary': 'Configure how product names and reference codes are printed on invoices via wizard',
    'description': """
        This module inherits account.move model to open a wizard 
        when the user clicks "Print" on invoices. The wizard lets users choose 
        between printing the invoice line with both product name and internal reference code, 
        or with the internal reference code only.
    """,
    'author': 'ENG/Farida Abdelkhalek',
    'depends': ['account'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/invoice_print_reference_wizard_views.xml',
        'views/report_invoice.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
