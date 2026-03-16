from odoo.osv import expression
from odoo.http import request

from odoo.addons.account.controllers.portal import PortalAccount


class PortalAccountJournal(PortalAccount):

    def _get_portal_invoice_journal_domain(self):
        """Return a domain to filter invoices by the journals configured on the current website.

        If no journals are configured (empty field), returns an empty domain
        so all invoices are shown (default behaviour).
        """
        website = getattr(request, 'website', None)
        if website and website.portal_invoice_journal_ids:
            return [('journal_id', 'in', website.portal_invoice_journal_ids.ids)]
        return []

    def _prepare_home_portal_values(self, counters):
        values = super()._prepare_home_portal_values(counters)
        journal_domain = self._get_portal_invoice_journal_domain()
        if not journal_domain:
            return values

        AccountMove = request.env['account.move']
        has_read = AccountMove.has_access('read')

        if 'invoice_count' in counters:
            values['invoice_count'] = (
                AccountMove.search_count(
                    expression.AND([self._get_invoices_domain('out'), journal_domain]),
                    limit=1,
                )
                if has_read else 0
            )
        if 'bill_count' in counters:
            values['bill_count'] = (
                AccountMove.search_count(
                    expression.AND([self._get_invoices_domain('in'), journal_domain]),
                    limit=1,
                )
                if has_read else 0
            )
        return values

    def _prepare_my_invoices_values(
        self, page, date_begin, date_end, sortby, filterby, domain=None, url="/my/invoices"
    ):
        journal_domain = self._get_portal_invoice_journal_domain()
        combined_domain = expression.AND([domain or [], journal_domain])
        return super()._prepare_my_invoices_values(
            page, date_begin, date_end, sortby, filterby,
            domain=combined_domain, url=url,
        )
