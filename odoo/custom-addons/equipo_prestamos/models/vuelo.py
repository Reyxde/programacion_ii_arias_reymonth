# models/vuelo.py
from odoo import fields, models


class Vuelo(models.Model):
    _name = 'equipo.prestamos.vuelo'
    _description = 'Vuelo'
    _order = 'fecha_salida desc, id desc'

    name = fields.Char(string='Número de vuelo', required=True)
    aerolinea_id = fields.Many2one(
        comodel_name='equipo.prestamos.aerolinea',
        string='Aerolínea',
        required=True,
        ondelete='restrict',
        index=True,
    )
    origen = fields.Char(string='Origen', required=True)
    destino = fields.Char(string='Destino', required=True)
    fecha_salida = fields.Date(
        string='Fecha de salida',
        default=fields.Date.context_today,
        required=True,
    )
    estado = fields.Selection(
        [
            ('programado', 'Programado'),
            ('en_vuelo', 'En vuelo'),
            ('aterrizado', 'Aterrizado'),
            ('cancelado', 'Cancelado'),
        ],
        string='Estado',
        default='programado',
        required=True,
    )
    tripulante_ids = fields.Many2many(
        comodel_name='equipo.prestamos.tripulante',
        relation='equipo_prestamos_vuelo_tripulante_rel',
        column1='vuelo_id',
        column2='tripulante_id',
        string='Tripulación',
    )
