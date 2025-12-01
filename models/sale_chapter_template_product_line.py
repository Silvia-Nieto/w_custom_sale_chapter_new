from odoo import models, fields, api

class SaleChapterTemplateProductLine(models.Model):
    _name = 'sale.chapter.template.product.line'
    _description = 'Product Line in Chapter Section Template'

    product_id = fields.Many2one('product.product', required=True)
    section_id = fields.Many2one('sale.chapter.template.section', required=True)
    
