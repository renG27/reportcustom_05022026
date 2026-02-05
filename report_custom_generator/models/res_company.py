# File: report_custom_generator/models/res_company.py

from odoo import models, fields

class ResCompany(models.Model):
    _inherit = 'res.company'

    # Field untuk upload gambar ISO
    iso_logo = fields.Binary(string="ISO Logo / Header Kanan")