from odoo import models, fields, api

class SaleOrderExtension(models.Model):
    _inherit = 'sale.order'

    chapter_template_ids = fields.Many2many(
        'sale.chapter.template',
        string='Chapter Templates'
    )
