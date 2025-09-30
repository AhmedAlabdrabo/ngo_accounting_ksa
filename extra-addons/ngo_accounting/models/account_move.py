# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError

class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_post(self):
        # Ensure each move has at least one attachment and required analytics on lines
        for move in self:
            # Check attachments
            attachment_count = self.env['ir.attachment'].search_count([
                ('res_model', '=', 'account.move'),
                ('res_id', '=', move.id),
            ])
            if attachment_count < 1:
                raise ValidationError(_('Each journal entry must have at least one evidence attachment.'))

            # Enforce analytic distribution on meaningful lines (income/expense/other lines with amounts)
            # In Odoo 17, analytic data is stored in json field `analytic_distribution` on move lines.
            missing_analytic_lines = []
            for line in move.line_ids.filtered(lambda l: not l.display_type and (abs(l.debit) > 0 or abs(l.credit) > 0)):
                # Skip pure tax/rounding lines by ignoring lines linked to tax_repartition_line
                if getattr(line, 'tax_repartition_line_id', False):
                    continue
                # Require an analytic distribution mapping
                if not getattr(line, 'analytic_distribution', None):
                    missing_analytic_lines.append(line)

            if missing_analytic_lines:
                # Build a concise message listing up to 5 accounts needing analytics
                sample = ', '.join({(l.account_id.code or '') + ' ' + (l.account_id.name or '') for l in missing_analytic_lines[:5]})
                raise ValidationError(_(
                    'Analytic dimensions are required on entry lines before posting.\n'
                    'Please set analytic allocation (e.g., Program, Project, Funding, Restriction, Cost Center).\n'
                    'Missing on accounts: %(accounts)s'
                ) % {'accounts': sample})
        return super().action_post()
