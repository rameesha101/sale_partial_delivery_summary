{
    'name': 'Sale Partial Delivery Summary',
    'version': '1.0',
    'summary': 'Track partial delivery progress in Sales Order',
    'depends': ['sale_stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_order_view.xml',
        'reports/sale_order_report.xml',
    ],
    'installable': True,
}
