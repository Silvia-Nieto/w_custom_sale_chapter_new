from odoo import models, fields, api

class SaleChapterTemplateSection(models.Model):
    _name = 'sale.chapter.template.section'
    _description = 'Chapter Section Template'

    name = fields.Char(required=True)
    chapter_id = fields.Many2one('sale.chapter.template', required=True, ondelete='cascade')
    product_line_ids = fields.One2many('sale.chapter.template.product.line', 'section_id', string='Productos')
    product_categ_id = fields.Many2one('product.category', string='Categoría de producto', required=True)
