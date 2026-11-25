{
    'name': 'Health Map.ai',
    'summary': 'Embed the live 3D health and geography map of Kerala and India',
    'description': """
Health Map.ai
=============

Adds a full-screen *Health Map* page to the Odoo website that embeds the live
map at https://healthmap-ai-eight.vercel.app/ in an iframe.

* Public route: /health-map
* Website menu entry: Health Map (top-level, can be moved in Website > Menus)
* No API keys, no Python dependencies, no external data stored in Odoo
    """,
    'version': '1.0.0',
    'category': 'Website/Website',
    'author': 'Health Map.ai',
    'website': 'https://healthmap-ai-eight.vercel.app/',
    'license': 'LGPL-3',
    'depends': ['website'],
    'data': [
        'views/health_map_templates.xml',
        'data/website_menu.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
