from odoo import fields, models


class Marca(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _description = 'Etiqueta'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Etiqueta')
    descripcion = fields.Char(string='Descripción')
    