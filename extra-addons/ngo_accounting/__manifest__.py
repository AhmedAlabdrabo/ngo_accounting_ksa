# -*- coding: utf-8 -*-
{
    'name': 'NGO Accounting (KSA)',
    'summary': 'Nonprofit accounting helpers for KSA (donations journal, attachments on posting, analytic seeds)',
    'version': '17.0.1.0.4',
    'category': 'Accounting/Localizations',
    'author': 'Your NGO / Ahmed Alabdrabo',
    'website': 'https://your-ngo.example',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'l10n_sa',
        'analytic',
        'mail',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/account_journals.xml',
        'data/account_accounts.xml',
        'data/analytic_plans.xml',
        'data/analytic_accounts.xml',
        'views/menu_shortcuts.xml',
    ],
    'demo': [],
    'application': False,
    'installable': True,
}
