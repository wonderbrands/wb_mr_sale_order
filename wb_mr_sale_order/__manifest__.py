{
    'name': 'M&R en WMS - Sale Order Extension',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Aniade campo M&R en WMS a los pedidos de venta',
    'autor': 'Sergio Guerrero',
    'depends': ['sale'],
    'data': [
        'security/security.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': False,
}