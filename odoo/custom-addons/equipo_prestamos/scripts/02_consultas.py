
#Reymonth Arias

#CONSULTAS

# Las preguntas 1 y 2 constan en el archivo 01_datos_demo.py 

# 3.Consultar todos los registros del primer modelo utilizando search().
aerolineas= Aerolinea.search([])
print(f"Total aerolíneas: {len(aerolineas)} -> {aerolineas.mapped('name')}")
# Total aerolíneas: 10 -> ['AVIANCA', 'LATFLY', 'ECUVUELO', 'VOLANDO', 'Selva Verde', 'Sky Ecuador', 'Ruta Andina', 'Costa Azul', 'Selva Verde', 'Viento Sur']

#4. Consultar un registro específico utilizando browse().
aerolinea_esp = Aerolinea.browse(5)
print("Browse ID:", aerolinea_esp.id, "| Nombre:", aerolinea_esp.name, "| Existe:", aerolinea_esp.exists())
#Browse ID: 5 | Nombre: Selva Verde | Existe: equipo.prestamos.aerolinea(5,)

#5. Consultar los registros aplicando un dominio con condiciones mediante search().
aerolineas_ec = Aerolinea.search([('pais', '=', 'Ecuador')])
print("Aerolíneas en Ecuador:", aerolineas_ec.mapped('name'))
#6. Modificar dos o más campos de un registro utilizando write().
aerolinea_esp.write({'name': 'Sky Ecuador Internacional', 'pais': 'Ecuador (Hub UIO)'})
print("Actualizado:", aerolinea_esp.id, aerolinea_esp.name, "|", aerolinea_esp.pais)
#Actualizado: 5 Sky Ecuador Internacional | Ecuador (Hub UIO)

#7. Modificar varios registros que cumplan una condición utilizando search() y write().
vuelos_act = Vuelo.search([
    ('estado', '=', 'programado'),
    ('origen', 'in', ['Quito', 'Perú']),
])
vuelos_act.write({
    'estado': 'en_vuelo',
    'destino': 'Guayaquil',
})
print("Vuelos actualizados:", vuelos_act.mapped('name'))

# Vuelos actualizados: ['04', 'V-02', 'V-01', '02']

# 8. Eliminar un registro utilizando unlink(), demostrando previamente que existe.
vuelo_eliminado = Vuelo.browse(5)
vuelo_eliminado.unlink()
print("Existe después de unlink():", bool(vuelo_eliminado.exists()))

'''
2026-12-16 19:31:36,576 61617 INFO odoo19_dev odoo.models.unlink: User #1 deleted equipo.prestamos.vuelo records with IDs: [5] 
True
>>> print("Existe después de unlink():", bool(vuelo_eliminado.exists()))
Existe después de unlink(): False
>>> 

'''

#9. Consultar los registros del segundo modelo que pertenecen a un registro específico del primer modelo.
aerolinea1 = Aerolinea.browse(1)
vuelo_aerolinea = Vuelo.search([('aerolinea_id', '=', aerolinea1.id)])
print(f"Vuelos de {aerolinea1.name}:", vuelo_aerolinea.mapped('name'))
#Vuelos de AVIANCA: ['04', 'V-01', '03', '01', '02']

# 10. Acceder desde el primer modelo a los registros relacionados mediante el campo relacional correspondiente.
vuelos_relacionados = aerolinea1.vuelo_ids
print(f"Vuelos relacionados por id ({aerolinea1.name}):", vuelos_relacionados.mapped('name'))
#Vuelos relacionados vía vuelo_ids (AVIANCA): ['04', 'V-01', '03', '01', '02']

#11.Consultar registros utilizando condiciones combinadas con operadores lógicos (&, | y !).
vuelos_or = Vuelo.search([
    '|',
    ('estado', '=', 'en_vuelo'),
    ('estado', '=', 'aterrizado'),
])
#equipo.prestamos.vuelo(4, 12, 11, 1)

vuelos_not = Vuelo.search([
    '!',
    ('estado', '=', 'cancelado'),
])
'''
>>> vuelos_not
equipo.prestamos.vuelo(4, 15, 14, 13, 12, 11, 3, 1)

'''
#12. Ordenar los resultados utilizando order y limitar la cantidad de registros con limit.
vuelos_ord = Vuelo.search([], order='fecha_salida desc, name asc', limit=2)

'''
>>> vuelos_ord
equipo.prestamos.vuelo(4, 11)
'''

#13.Aplicar paginación utilizando limit y offset.
pagina_1 = Vuelo.search([], order='id asc', limit=2, offset=0)
pagina_2 = Vuelo.search([], order='id asc', limit=2, offset=2)

# 14. Consultar información utilizando campos relacionados y demostrar cómo se accede a los datos de la relación.
for vuelo in Vuelo.search([], limit=5):
    print('Vuelo:', vuelo.name)
    print('Aerolínea:', vuelo.aerolinea_id.name, '| País:', vuelo.aerolinea_id.pais)
    print('Tripulación:', vuelo.tripulante_ids.mapped('name'))

'''

Vuelo: 04
Aerolínea: AVIANCA | País: Ecuador
Tripulación: ['Jon Alvarez', 'Pedro Perez']
Vuelo: V-05
Aerolínea: Sky Ecuador Internacional | País: Ecuador (Hub UIO)
Tripulación: []
Vuelo: V-04
Aerolínea: VOLANDO | País: Chile
Tripulación: []
Vuelo: V-03
Aerolínea: ECUVUELO | País: Ecuador
Tripulación: []
Vuelo: V-02
Aerolínea: LATFLY | País: Argentina
Tripulación: []
>>> 


'''
#15. Realizar un conteo de registros utilizando search_count().
total_vuelos = Vuelo.search_count([])
'''
>>> total_vuelos = Vuelo.search_count([])
>>> 
>>> total_vuelos
9
>>> 
'''

#16. Agrupar registros por un campo del modelo utilizando _read_group() y el agregado id:count.
v_estado = Vuelo._read_group(domain=[], groupby=['estado'], aggregates=['id:count'])
for estado, conteo in v_estado:
    print(f"Estado '{estado}': {conteo} vuelos")

'''
>>> v_estado = Vuelo._read_group(domain=[], groupby=['estado'], aggregates=['id:count'])
>>> for estado, conteo in v_estado:
...     print(f"Estado '{estado}': {conteo} vuelos")
... 
Estado 'cancelado': 1 vuelos
Estado 'en_vuelo': 4 vuelos
Estado 'programado': 4 vuelos
>>> 
'''
#17. Calcular la sumatoria de un campo numérico utilizando sum.
suma_ids = Vuelo._read_group(domain=[], groupby=[], aggregates=['id:sum'])
'''
>> suma_ids
[(75,)]
'''
#18. Calcular el promedio de un campo numérico utilizando avg.

promedio_ids = Vuelo._read_group(domain=[], groupby=[], aggregates=['id:avg'])

'''
>>> promedio_ids
[(8.333333333333334,)]
>>> 

'''
#19. Obtener valores mínimos y máximos utilizando min y max.

min_max_ids = Vuelo._read_group(domain=[], groupby=[], aggregates=['id:min', 'id:max'])
min_id, max_id = min_max_ids[0]

'''
>>> min_max_ids
[(1, 15)]

'''
#20. Realizar una consulta que combine al menos dos agregaciones y una agrupación, presentando una interpretación del resultado obtenido.
analisis_estado = Vuelo._read_group(
    domain=[],
    groupby=['estado'],
    aggregates=['id:count', 'id:sum', 'id:avg'],
)
for estado, cant_vuelos, suma_id, prom_id in analisis_estado:
    prom_fmt = round(prom_id or 0.0, 2)
    print(f"Estado: {estado} | Vuelos: {cant_vuelos} | Suma de IDs: {suma_id} | Promedio de IDs: {prom_fmt}")



'''
>>> analisis_estado = Vuelo._read_group(
...     domain=[],
...     groupby=['estado'],
...     aggregates=['id:count', 'id:sum', 'id:avg'],
... )
>>> for estado, cant_vuelos, suma_id, prom_id in analisis_estado:
...     prom_fmt = round(prom_id or 0.0, 2)
...     print(f"Estado: {estado} | Vuelos: {cant_vuelos} | Suma de IDs: {suma_id} | Promedio de IDs: {prom_fmt}")
... 
Estado: cancelado | Vuelos: 1 | Suma de IDs: 2 | Promedio de IDs: 2.0
Estado: en_vuelo | Vuelos: 4 | Suma de IDs: 28 | Promedio de IDs: 7.0
Estado: programado | Vuelos: 4 | Suma de IDs: 45 | Promedio de IDs: 11.25

Interpretación: Al agrupar por 'estado' y combinar 'id:count' con 'id:sum' y 'id:avg', 
se observa cuántos vuelos tiene cada estado operativo y cómo se distribuyen los registros creados 
a lo largo del tiempo (los IDs más altos suelen corresponder a vuelos creados más recientemente).
>>> 

'''