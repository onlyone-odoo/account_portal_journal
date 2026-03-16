{
    'name': 'Portal Invoice Journal Filter',
    'version': '18.0.1.0.0',
    'summary': 'Restrict portal invoices visibility by journal per website',
    'category': 'Accounting/Accounting',
    "author": "Be OnlyOne",
    "maintainers": ["onlyone-odoo"],
    "website": "https://onlyone.odoo.com/",
    'license': 'LGPL-3',
    'depends': ['account', 'website'],
    'data': [
        'views/website_views.xml',
    ],
    'installable': True,
    'auto_install': False,
}
