# GFunciones  son bloques de codigo que realiza una tarea especifica y que 
# son reutilizable

def saludar():
    print("Hola, bienvidos al curso de Python")  

# Funcione con parametros
def saludo(nombre):
    print('Hola '+nombre+ ' bienvenido a clases')
    
# Funcion que devuelve valores 
def suma(a, b): 
    return a + b 

# establecer valor por defecto para los parametro de una funcion
def bienvenida (nombre = 'Estudiante'):
    print('Bienvenido ', nombre)
    
# Funcion con argumentos variables
def sumador(*args):
    return sum(args)

# Llamada a la funcion
saludo('Alejandro')
saludar()
resultado = suma(10, 4)
print("La suma es:", resultado)
bienvenida()
bienvenida('Alejandro')
print(sumador(1,2,3,4,5 ))
print(sumador(6,7,8))

