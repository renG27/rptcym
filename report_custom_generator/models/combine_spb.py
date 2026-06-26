# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError
from collections import defaultdict

class CombineSpb(models.Model):
    _name = 'combine.spb'
    _description = 'Combined SPB'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default=lambda self: _('New'))
    job_order_id = fields.Many2one('job.order', string='Job Order', readonly=True)
    source_document_names = fields.Text(string='Source Documents', readonly=True)
    
    # These are the combined product lines
    line_ids = fields.One2many('combine.spb.line', 'combine_id', string='Combined Lines')
    
    # This links back to all the original pickings
    picking_ids = fields.Many2many('stock.picking', string='Source Pickings', readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('combine.spb') or _('New')
        return super(CombineSpb, self).create(vals_list)

class CombineSpbLine(models.Model):
    _name = 'combine.spb.line'
    _description = 'Combined SPB Line'

    combine_id = fields.Many2one('combine.spb', string='Combined SPB', required=True, ondelete='cascade')
    product_id = fields.Many2one('product.product', string='Product', readonly=True)
    product_uom_qty = fields.Float(string='Demand', readonly=True)
    quantity_done = fields.Float(string='Done', readonly=True)
    product_uom_id = fields.Many2one('uom.uom', string='Unit of Measure', readonly=True)

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def action_combine_spb(self):
        """
        This is the method called by the 'Action' button.
        It creates one new 'combine.spb' record and opens its form view.
        """
        if not self:
            raise UserError(_('Please select at least one picking to combine.'))

        # --- 1. Validation Check ---
        first_job_order = self[0].job_order_id
        if not first_job_order:
            raise UserError(_('The first picking ({}S) has no Job Order.').format(self[0].name))

        for pick in self:
            if pick.job_order_id != first_job_order:
                raise UserError(_('Not all pickings have the same Job Order. {} has {} but expected {}.')
                    .format(pick.name, pick.job_order_id.name, first_job_order.name))

        # --- 2. Aggregate Data ---
        source_docs = self.mapped('origin')
        combined_lines_map = defaultdict(lambda: {'demand': 0.0, 'done': 0.0})
        
        for pick in self:
            for line in pick.move_ids_without_package:
                product = line.product_id
                key = product.id 
                
                combined_lines_map[key]['product_id'] = product.id
                combined_lines_map[key]['product_uom_id'] = line.product_uom.id
                combined_lines_map[key]['demand'] += line.product_uom_qty
                combined_lines_map[key]['done'] += line.quantity_done

        # --- 3. Format Data for the new record ---
        spb_lines = []
        for data in combined_lines_map.values():
            spb_lines.append((0, 0, {
                'product_id': data['product_id'],
                'product_uom_id': data['product_uom_id'],
                'product_uom_qty': data['demand'],
                'quantity_done': data['done'],
            }))
            
        # --- 4. Create the new 'combine.spb' record ---
        new_spb = self.env['combine.spb'].create({
            'job_order_id': first_job_order.id,
            'source_document_names': ", ".join(source_docs),
            'picking_ids': [(6, 0, self.ids)],
            'line_ids': spb_lines,
        })

        # --- 5. Return an action to open the new record's form ---
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'combine.spb',
            'res_id': new_spb.id,
            'view_mode': 'form',
            'target': 'current',
        }