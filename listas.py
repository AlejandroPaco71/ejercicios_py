# Listas
frutas = ['Manzana', 'Fresa', 'naranjas', 'Pera', 'Maracuyá']
print(frutas)
print (frutas[0])
print (frutas [4])
print (frutas[-2])
print(frutas[1:4]) 

# Metdos de listas
numeros = [1,2,3,4,5]
# Adicionar elementos a una lista
numeros.append(6)
print(numeros)

# Inserta el elemento en la posicion definida 
numeros.insert(0, -1)
print(numeros) 

numeros.insert(1, 0)
print(numeros)
# Elimina un elemento en su primera aparicion
numeros.remove(1)
print(numeros)

# Verificar si un elemento se encuentra en la lista
print(4 in numeros)

# Tamanño de la lista
print(len(numeros))

# Elimina el contenido de la lista
numeros.clear()
print(numeros)