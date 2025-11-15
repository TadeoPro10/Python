#Crea una lista con los cuadros de los n primeros numeros naturales
def cuadros_naturales(n):
    return [i**2 for i in range(1, n+1)]

print(cuadros_naturales(10))

#Crea una lista con los cubos de los n primeros numeros naturales
def cubos_naturales(n):
    return [i**3 for i in range(1, n+1)]

print(cubos_naturales(10))