#Instancia de modelo
Etiqueta=env['equipo.prestamos.etiqueta']
Equipo=env['equipo.prestamos.equipo']
#Recuperar datos de la base de datos
etiquetas= Etiqueta.search([])
equipos= Equipo.search([])
#Imprimir ids
etiquetas
etiquetas.ids

# Ver vista de un campo especifico
etiquetas.mapped('name')


#Tamaño de un arreglo de modelos
len(arreglo)
len(etiquetas)

#Filtrar datos de la base de datos
equipos.filtered(lambda  e: e.estado == 'disponible')

#Ordenar datos
equipos.sorted('name', reverse=True)

#borrar cache de shell
env.cr.rollback()
env.invalidate_all() # luego volver a montar los modelos y consultar en base de datos

# Crear conjuntos
a = Equipo.browse([1,2,3])
b = Equipo.browse([2,3,4])
# Union
a|b
# Interseccion 
a & b
#Resta 
a - b

# Recorrer un recordset
Equipo=env['equipo.prestamos.equipo']
equipos= Equipo.search([])
for equipo in equipos:
    print('Nombre del equipo: ' + equipo.name)
    if (equipo.marca_id):
            print("marca: " +equipo.marca_id.name)


for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo' + prestamo.equipo_id.name)

#Ver el usuario conectado
env.user.name
