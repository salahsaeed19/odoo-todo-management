{
    'name': 'To-Do Management',
    'author': 'Eng.Salah ElDin Saeed Abu Saif',
    'version': '1.0',
    'summary': 'Manage your to-do tasks efficiently',
    'description': 'A module to manage to-do tasks with priorities and deadlines.',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/todo_menu.xml',
        'views/todo_task_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
    'images': ['static/description/icon.png'],
    'sequence': 4,
}