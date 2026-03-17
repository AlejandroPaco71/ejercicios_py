# Tuplas (inmutables)
numeros = (1,2,5,4,5,6)
# Imprimiento un elemento
print (numeros [3])
# Ocurrencia
print(numeros.count(5))
print(numeros.index(5))

# Diccionarios -> Almacen a pares de clave-valor
mi_diccionario = {'nombre': 'Bruno Diaz','edad':25,'ciudad':'La Paz'}
print(mi_diccionario)
# Acceder a un valor
print(mi_diccionario['nombre'])
print(mi_diccionario['ciudad']) 

# Agregar elementos
mi_diccionario['profesion'] = 'Ingeniero'
print(mi_diccionario)

# Eliminar un elemento
del mi_diccionario['ciudad']
print (mi_diccionario)
# Obtener claves del diccionario
print(mi_diccionario.keys())

# Obtgener valores del diccionario
print(mi_diccionario.values())

# Verificar si una clave existe 
if 'ciudad' in mi_diccionario:
     print("Clave encontrada")
     
# Recorrido de un diccionario 
for clave, valor in mi_diccionario.items():
    print('Clave: ',clave,' Valor: ',valor)
 