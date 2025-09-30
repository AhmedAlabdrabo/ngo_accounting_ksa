# -*- coding: utf-8 -*-
{
    'name': "NGO Core",
    'summary': "الأساس الوظيفي لمنظمات العمل الخيري في أودو",
    'description': """
يوفر هذا الموديول الأساس التنظيمي والتجهيزي لحلول القطاع الخيري (قوائم، مجموعات، تعريب مبدئي).
    """,
    'author': "Your Organization",
    'website': "https://example.org",
    'category': 'Nonprofit',
    'version': '17.0.1.0.0',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'contacts',
        'mail',
        'account',
        'analytic',
        'website',
        'payment',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/menuitems.xml',
    ],
    'demo': [],
    'application': True,
}
