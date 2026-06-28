# -*- coding: utf-8 -*-
"""Model definitions for customizing invoice printing behavior."""

from odoo import fields, models


class AccountMove(models.Model):
    """Inherited account.move to add invoice printing configuration."""

    _inherit = 'account.move'

    print_product_mode = fields.Selection(
        selection=[
            ('both', 'Product Name & Reference'),
            ('code_only', 'Reference Only'),
        ],
        string='Print Product Mode',
        default='both',
        required=True,
        help='Choose how products are printed on the invoice document.',
    )

    def action_print_pdf(self) -> dict:
        """Override action_print_pdf to open the print options wizard first."""
        if self.env.context.get('force_print'):
            return super(AccountMove, self).action_print_pdf()

        # Open the wizard for selecting print mode
        return {
            'name': 'Print Invoice Options',
            'type': 'ir.actions.act_window',
            'res_model': 'invoice.print.reference.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_move_ids': [(6, 0, self.ids)],
                'default_print_product_mode': self[0].print_product_mode if self else 'both',
            }
        }
