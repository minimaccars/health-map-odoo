from odoo import http
from odoo.http import request

HEALTH_MAP_URL = 'https://healthmap-ai-eight.vercel.app/'


class HealthMapController(http.Controller):

    @http.route('/health-map', type='http', auth='public', website=True, sitemap=True)
    def health_map(self, **kwargs):
        return request.render('health_map_ai.health_map_page', {
            'map_url': HEALTH_MAP_URL,
        })
