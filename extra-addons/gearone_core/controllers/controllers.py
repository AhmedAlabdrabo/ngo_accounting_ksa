# -*- coding: utf-8 -*-
# from odoo import http


# class GearoneCore(http.Controller):
#     @http.route('/gearone_core/gearone_core', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/gearone_core/gearone_core/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('gearone_core.listing', {
#             'root': '/gearone_core/gearone_core',
#             'objects': http.request.env['gearone_core.gearone_core'].search([]),
#         })

#     @http.route('/gearone_core/gearone_core/objects/<model("gearone_core.gearone_core"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('gearone_core.object', {
#             'object': obj
#         })

