# models/tripulante.py
from odoo import fields, models


class Tripulante(models.Model):
    _name = 'equipo.prestamos.tripulante'
    _description = 'Tripulante'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Tripulante')
    cargo = fields.Selection([
        ('piloto', 'Piloto'),
        ('copiloto', 'Copiloto'),
        ('auxiliar', 'Auxiliar de vuelo'),
    ], string='Cargo')
