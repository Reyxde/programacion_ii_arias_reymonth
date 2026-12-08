from odoo import fields, models


class Aerolinea(models.Model):
    _name = 'equipo.prestamos.aerolinea'
    _description = 'Aerolínea'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código')
    pais = fields.Char(string='País')

    vuelo_ids = fields.One2many(
        comodel_name='equipo.prestamos.vuelo',
        inverse_name='aerolinea_id',
        string='Vuelos',
    )

    
