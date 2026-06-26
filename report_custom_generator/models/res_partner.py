from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'

    # Menambahkan field PIC
    pic = fields.Char(string="PIC / Contact Person")