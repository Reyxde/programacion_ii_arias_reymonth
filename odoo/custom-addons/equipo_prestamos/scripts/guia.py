# -*- coding: utf-8 -*-
"""
Resolución de las 20 actividades en el entorno Shell de Odoo:
1. CRUD (actividades 1.1 a 1.9)
2. Consultas y relaciones (actividades 2.1 a 2.6)
3. Agregaciones y análisis de información (actividades 3.1 a 3.6)
"""

Aerolinea = env['equipo.prestamos.aerolinea']
Vuelo = env['equipo.prestamos.vuelo']
Tripulante = env['equipo.prestamos.tripulante']

if 'pasajeros_count' not in Vuelo._fields:
    from odoo import fields
    Vuelo._add_field('pasajeros_count', fields.Integer(string='Pasajeros', default=0))
    env.cr.execute(
        'ALTER TABLE equipo_prestamos_vuelo ADD COLUMN IF NOT EXISTS pasajeros_count integer DEFAULT 0'
    )


# =====================================================================
# 1. CREACIÓN Y ADMINISTRACIÓN DE REGISTROS (CRUD)
# =====================================================================

# 1.2 Crear al menos cinco registros en el primer modelo utilizando create()
print("\n--- 1.2 Crear 5 registros en Aerolinea con create() ---")
a1 = Aerolinea.create({'name': 'Sky Ecuador', 'codigo': 'SKY-EC', 'pais': 'Ecuador'})
a2 = Aerolinea.create({'name': 'Ruta Andina', 'codigo': 'RTA-AN', 'pais': 'Bolivia'})
a3 = Aerolinea.create({'name': 'Costa Azul', 'codigo': 'CST-AZ', 'pais': 'Perú'})
a4 = Aerolinea.create({'name': 'Selva Verde', 'codigo': 'SLV-VD', 'pais': 'Brasil'})
a5 = Aerolinea.create({'name': 'Viento Sur', 'codigo': 'VNT-SR', 'pais': 'Argentina'})
lote_crud = a1 | a2 | a3 | a4 | a5
print("Creadas:", lote_crud.mapped('name'))

# 1.3 Crear al menos cinco registros en el segundo modelo con relación al primero
print("\n--- 1.3 Crear 5 registros en Vuelo relacionados con Aerolinea ---")
v1 = Vuelo.create({'name': 'SKY-11', 'aerolinea_id': a1.id, 'origen': 'UIO', 'destino': 'GPS', 'pasajeros_count': 110})
v2 = Vuelo.create({'name': 'RTA-22', 'aerolinea_id': a2.id, 'origen': 'LPB', 'destino': 'UIO', 'pasajeros_count': 88})
v3 = Vuelo.create({'name': 'CST-33', 'aerolinea_id': a3.id, 'origen': 'LIM', 'destino': 'CUZ', 'pasajeros_count': 134})
v4 = Vuelo.create({'name': 'SLV-44', 'aerolinea_id': a4.id, 'origen': 'MAO', 'destino': 'GRU', 'pasajeros_count': 152})
v5 = Vuelo.create({'name': 'VNT-55', 'aerolinea_id': a5.id, 'origen': 'EZE', 'destino': 'SCL', 'pasajeros_count': 120})
print("Vuelos creados:", (v1 | v2 | v3 | v4 | v5).mapped('name'))

# 1.4 Consultar todos los registros del primer modelo utilizando search()
print("\n--- 1.4 Todos los registros de Aerolinea con search([]) ---")
todas_aerolineas = Aerolinea.search([])
print(f"Total aerolíneas: {len(todas_aerolineas)} -> {todas_aerolineas.mapped('name')}")

# 1.5 Consultar un registro específico utilizando browse()
print("\n--- 1.5 Registro específico con browse() ---")
aerolinea_browse = Aerolinea.browse(a1.id)
print("Browse ID:", aerolinea_browse.id, "| Nombre:", aerolinea_browse.name, "| Existe:", aerolinea_browse.exists())

# 1.6 Consultar registros aplicando un dominio con condiciones mediante search()
print("\n--- 1.6 Search con dominio ---")
aerolineas_ec = Aerolinea.search([('pais', '=', 'Ecuador')])
print("Aerolíneas en Ecuador:", aerolineas_ec.mapped('name'))

# 1.7 Modificar dos o más campos de un registro utilizando write()
print("\n--- 1.7 Modificar dos o más campos con write() ---")
a1.write({'name': 'Sky Ecuador Internacional', 'pais': 'Ecuador (Hub UIO)'})
print("Actualizado:", a1.id, a1.name, "|", a1.pais)

# 1.8 Modificar varios registros que cumplan una condición utilizando search() y write()
print("\n--- 1.8 Modificar varios registros con search() y write() ---")
vuelos_programados = Vuelo.search([('id', 'in', [v1.id, v2.id, v3.id]), ('estado', '=', 'programado')])
vuelos_programados.write({'estado': 'en_vuelo', 'pasajeros_count': 145})
print("Vuelos actualizados a en_vuelo:", vuelos_programados.mapped('name'))

# 1.9 Eliminar un registro utilizando unlink(), demostrando previamente que existe
print("\n--- 1.9 Verificar existencia y eliminar con unlink() ---")
objetivo_borrar = Aerolinea.browse(a5.id)
print("Antes de unlink -> exists():", bool(objetivo_borrar.exists()), "| search_count:", Aerolinea.search_count([('id', '=', a5.id)]))
objetivo_borrar.unlink()
print("Después de unlink -> exists():", bool(objetivo_borrar.exists()), "| search_count:", Aerolinea.search_count([('id', '=', a5.id)]))


# =====================================================================
# 2. CONSULTAS Y RELACIONES
# =====================================================================

# 2.1 Consultar los registros del segundo modelo que pertenecen a un registro específico del primero
print("\n--- 2.1 Vuelos de una aerolínea específica mediante search() ---")
vuelos_de_a1 = Vuelo.search([('aerolinea_id', '=', a1.id)])
print(f"Vuelos de {a1.name}:", vuelos_de_a1.mapped('name'))

# 2.2 Acceder desde el primer modelo a los registros relacionados mediante el campo relacional
print("\n--- 2.2 Acceso desde primer modelo vía One2many (vuelo_ids) ---")
print(f"vuelo_ids de {a1.name}:", a1.vuelo_ids.mapped('name'))

# 2.3 Consultar registros utilizando condiciones combinadas con operadores lógicos (&, | y !)
print("\n--- 2.3 Dominio con operadores &, | y ! ---")
vuelos_combinados = Vuelo.search([
    '&',
    ('pasajeros_count', '>', 100),
    '|',
    ('estado', '=', 'en_vuelo'),
    ('estado', '=', 'aterrizado'),
    '!',
    ('destino', '=', 'SCL'),
])
print("Vuelos filtrados (&, |, !):", vuelos_combinados.mapped('name'))

# 2.4 Ordenar los resultados utilizando order y limitar la cantidad con limit
print("\n--- 2.4 Ordenar con order y limitar con limit ---")
vuelos_top2 = Vuelo.search([], order='pasajeros_count desc, id asc', limit=2)
print("Top 2 vuelos por pasajeros:", [(v.name, v.pasajeros_count) for v in vuelos_top2])

# 2.5 Aplicar paginación utilizando limit y offset
print("\n--- 2.5 Paginación con limit y offset ---")
pagina_1 = Vuelo.search([], order='id asc', limit=2, offset=0)
pagina_2 = Vuelo.search([], order='id asc', limit=2, offset=2)
print("Página 1:", pagina_1.mapped('name'))
print("Página 2:", pagina_2.mapped('name'))

# 2.6 Consultar información utilizando campos relacionados y demostrar cómo se accede a los datos
print("\n--- 2.6 Acceso a datos de la relación desde Vuelo ---")
for vuelo in Vuelo.search([], limit=5):
    tripulantes_nombres = ", ".join(vuelo.tripulante_ids.mapped('name')) or "Sin asignar"
    print(f"Vuelo {vuelo.name} | Aerolínea: {vuelo.aerolinea_id.name} ({vuelo.aerolinea_id.pais}) | Tripulación: {tripulantes_nombres}")


# =====================================================================
# 3. AGREGACIONES Y ANÁLISIS DE INFORMACIÓN
# =====================================================================

# 3.1 Realizar un conteo de registros utilizando search_count()
print("\n--- 3.1 Conteo con search_count() ---")
total_vuelos = Vuelo.search_count([])
print("Total de vuelos:", total_vuelos)

# 3.2 Agrupar registros por un campo del modelo utilizando _read_group() y id:count
print("\n--- 3.2 Agrupar por estado con _read_group() y id:count ---")
por_estado = Vuelo._read_group(domain=[], groupby=['estado'], aggregates=['id:count'])
for estado, conteo in por_estado:
    print(f"Estado '{estado}': {conteo} vuelos")

# 3.3 Calcular la sumatoria de un campo numérico utilizando sum
print("\n--- 3.3 Sumatoria de pasajeros_count con sum ---")
suma_pasajeros = Vuelo._read_group(domain=[], groupby=[], aggregates=['pasajeros_count:sum'])
print("Suma total de pasajeros:", suma_pasajeros[0][0])

# 3.4 Calcular el promedio de un campo numérico utilizando avg
print("\n--- 3.4 Promedio de pasajeros_count con avg ---")
promedio_pasajeros = Vuelo._read_group(domain=[], groupby=[], aggregates=['pasajeros_count:avg'])
print("Promedio de pasajeros por vuelo:", round(promedio_pasajeros[0][0] or 0.0, 2))

# 3.5 Obtener valores mínimos y máximos utilizando min y max
print("\n--- 3.5 Mínimo y máximo de pasajeros_count con min y max ---")
min_max_pasajeros = Vuelo._read_group(domain=[], groupby=[], aggregates=['pasajeros_count:min', 'pasajeros_count:max'])
min_val, max_val = min_max_pasajeros[0]
print(f"Mínimo de pasajeros: {min_val} | Máximo de pasajeros: {max_val}")

# 3.6 Combinar al menos dos agregaciones y una agrupación + interpretación
print("\n--- 3.6 Dos agregaciones + agrupación e interpretación ---")
analisis_estado = Vuelo._read_group(
    domain=[],
    groupby=['estado'],
    aggregates=['id:count', 'pasajeros_count:sum', 'pasajeros_count:avg'],
)
for estado, cant_vuelos, total_pax, prom_pax in analisis_estado:
    prom_fmt = round(prom_pax or 0.0, 2)
    print(f"Estado: {estado} | Vuelos: {cant_vuelos} | Total pasajeros: {total_pax} | Promedio pasajeros: {prom_fmt}")

print(
    "Interpretación: Al cruzar el conteo de vuelos ('id:count') con la suma y el promedio de "
    "'pasajeros_count' agrupados por 'estado', se identifica qué estados concentran mayor "
    "volumen operativo y ocupación promedio por vuelo (por ejemplo, vuelos aterrizados o en vuelo "
    "frente a programados o cancelados)."
)

# Descomenta la siguiente línea si deseas confirmar en BD los cambios hechos en 02_consultas.py:
# env.cr.commit()

