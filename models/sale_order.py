from odoo import models, fields, api, _

import logging

_logger = logging.getLogger(__name__)


class SaleOrderInherit(models.Model):
    _inherit = 'sale.order'
    
    bulk_analytic = fields.Json(string='Default Analytic')
    analytic_precision = fields.Integer(
        store=False,
        default=lambda self: self.env['decimal.precision'].precision_get("Percentage Analytic"),
    )

    def _prepare_invoice(self):
        vals = super(SaleOrderInherit, self)._prepare_invoice()
        vals['bulk_analytic'] = self.bulk_analytic
        return vals


class SaleOrderLineInherit(models.Model):
    _inherit = 'sale.order.line'

    @api.depends('order_id.partner_id', 'order_id.bulk_analytic', 'product_id')
    def _compute_analytic_distribution(self):
        for line in self:
            if line.order_id.bulk_analytic:
                line.analytic_distribution = line.order_id.bulk_analytic
        super()._compute_analytic_distribution()
