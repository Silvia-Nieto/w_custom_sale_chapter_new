from odoo import models, fields, api

class SaleChapterTemplate(models.Model):
    _name = 'sale.chapter.template'
    _decription = 'Chapter Template'

    name = fields.Char(string='Nombre', required=True)
    description=fields.Text(string='Descripcion')
    section_ids =fields.One2many('sale.chapter.template.section', 'chapter_id', string="Secciones")

