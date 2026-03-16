from odoo import fields, models


class Website(models.Model):
    _inherit = 'website'

    portal_invoice_journal_ids = fields.Many2many(
        comodel_name='account.journal',
        string="Portal Invoice Journals",
        domain="[('type', 'in', ['sale', 'purchase'])]",
        help="Journals visible in the customer portal invoices list. "
             "Leave empty to show invoices from all journals.",
    )
