# File: report_custom_generator/models/res_company.py

from odoo import models, fields

class ResCompany(models.Model):
    _inherit = 'res.company'

    # Field untuk upload gambar ISO
    iso_logo = fields.Binary(string="ISO Logo / Header Kanan")
    iso_logo_spb = fields.Binary(string="ISO Logo SPB / Header Kanan")
    iso_logo_pr = fields.Binary(string="ISO Logo PR / Header Kanan")