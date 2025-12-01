{
    'name': 'W - Sale Chapters',
    'version': '1.0.0',
    'summary': 'Capítulos y secciones para ofertas de venta con integración de tarifas',
    'description': 'Permite gestionar estructuras de capítulos reutilizables en ofertas de venta y añadir productos por sección con integración de tarifas personalizadas.',
    'category': 'Sales',
    'author': 'Silvia Nieto, Wavext',
    'depends': ['sale', 'product', 'w_custom_tariff_new'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_chapter_template_views.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
