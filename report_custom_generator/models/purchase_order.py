# -*- coding: utf-8 -*-
from odoo import models, fields, api

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    sequence = fields.Integer(string="Sequence", copy=False, readonly=True, index=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if 'company_id' in vals:
                vals['sequence'] = self.env['ir.sequence'].with_company(vals['company_id']).next_by_code('purchase.order.custom.seq') or 0
            else:
                vals['sequence'] = self.env['ir.sequence'].next_by_code('purchase.order.custom.seq') or 0
        return super(PurchaseOrder, self).create(vals_list)