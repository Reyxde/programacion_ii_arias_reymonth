#Reymonth Arias

# 1. Crear al menos cinco registros en el primer modelo utilizando create().

Aerolinea = env['equipo.prestamos.aerolinea']


Aerolinea.create({'name': 'Sky Ecuador', 'codigo': 'SKY-EC', 'pais': 'Ecuador'})
Aerolinea.create({'name': 'Ruta Andina', 'codigo': 'RTA-AN', 'pais': 'Bolivia'})
Aerolinea.create({'name': 'Costa Azul', 'codigo': 'CST-AZ', 'pais': 'Perú'})
Aerolinea.create({'name': 'Selva Verde', 'codigo': 'SLV-VD', 'pais': 'Brasil'})
Aerolinea.create({'name': 'Viento Sur', 'codigo': 'VNT-SR', 'pais': 'Argentina'})

env.cr.commit()

print('=== DATOS DE PRUEBA CARGADOS ===')
print('Aerolíneas :', Aerolinea.search_count([]))

#Aerolíneas : 10

#Creación de campos en Aerolineas
#2.Crear al menos cinco registros en el segundo modelo, estableciendo correctamente la relación con los registros del primer modelo.

Vuelo = env['equipo.prestamos.vuelo']
Vuelo.create({'name': 'V-01', 'aerolinea_id': 1 , 'origen': 'Quito', 'destino': 'Perú'})
Vuelo.create({'name': 'V-02', 'aerolinea_id': 2 , 'origen': 'Perú', 'destino': 'Buenos Aires'})
Vuelo.create({'name': 'V-03', 'aerolinea_id': 3 , 'origen': 'Argentina', 'destino': 'Lima'})
Vuelo.create({'name': 'V-04', 'aerolinea_id': 4 , 'origen': 'Bogotá', 'destino': 'Cuenca'})
Vuelo.create({'name': 'V-05', 'aerolinea_id': 5 , 'origen': 'Manta', 'destino': 'Andorra'})


env.cr.commit()
total = Vuelo.search_count([])
print(f"Total en la base de datos: {total}")

# Total en la base de datos: 10
