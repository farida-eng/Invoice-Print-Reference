# -*- coding: utf-8 -*-
"""Wizard for selecting invoice printing options."""

from odoo import fields, models


class InvoicePrintReferenceWizard(models.TransientModel):
    """Transient model to allow users to select print mode for invoices."""

    _name = 'invoice.print.reference.wizard'
    _description = 'Invoice Print Reference Wizard'

    print_product_mode = fields.Selection(
        selection=[
            ('both', 'Product Name & Reference'),
            ('code_only', 'Reference Only'),
        ],
        string='Print Product Mode',
        default='both',
        required=True,
    )

    move_ids = fields.Many2many(
        comodel_name='account.move',
        string='Invoices',
        required=True,
    )

    def action_confirm_print(self) -> dict:
        """Confirm choices and execute printing action."""
        self.ensure_one()
        # Save choice to invoices
        self.move_ids.write({'print_product_mode': self.print_product_mode})
        # Trigger printing with force_print in context to bypass wizard reopening
        return self.move_ids.with_context(force_print=True).action_print_pdf()
