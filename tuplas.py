print("\n Creación de tuplas")
mi_tupla= (1,2,3,4,5)
print(mi_tupla)

mi_tupla= 1,2,3,4
print(mi_tupla)

mi_tupla= ()
print(mi_tupla)

print("\nTuplas con un solo elemento")
mi_tupla= (2,)
print(mi_tupla)

mi_tupla= 2,
print(mi_tupla)

print("\nElementos de una tupla")
mi_tupla= (1,2,3,4,5)
print(len(mi_tupla))

print("\nUnion de tuplas")
print(mi_tupla + (6,7,8))

print("\nMultiplicación de tuplas")
print(mi_tupla * 2)

print("\nOperadores in y not in")
print(10 in mi_tupla)
print(10 not in mi_tupla)

print("\nIntercambio de valores en tuplas")
a= 1
b= 3
c= 5
(a, b, c)= c, b, a
print(a,b,c)