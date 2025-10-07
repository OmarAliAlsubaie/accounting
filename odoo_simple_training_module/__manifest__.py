{
    'name': 'Simple Training Module',
    'version': '1.0.0',
    'summary': 'A tiny module for Odoo 17 training and interviews',
    'description': 'Provides a simple Training Course model, views, access rights and demo data - ideal for learning Odoo module structure.',
    'author': 'Generated',
    'category': 'Education',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/training_course_views.xml',
        'views/training_course_menu.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
