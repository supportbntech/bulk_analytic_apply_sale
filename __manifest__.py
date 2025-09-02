{
    'name': 'Bulk Analytic Apply/Sales',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Apply Analytic Account on all lines based on the parent record',
    'description': """
    """,
    'author': 'Slomax',
    'depends': ['bulk_analytic_apply', 'sale_management'],
    'data': [
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'auto_install': True,
    'license': 'OPL-1',
}