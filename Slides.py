print("\nVariables apuntando a la misma lista")
mi_lista1= [4,0,5,3,8]
mi_lista2= mi_lista1
print(mi_lista2)

mi_lista1[1]= 9
print(mi_lista2)

print("\nCopia de la lista")
mi_lista1= [4,0,5,3,8]
mi_lista2= mi_lista1[:]
mi_lista2[2]= 1 
print(mi_lista1)
print(mi_lista2)

print("\nCopia parcial de la lista")
mi_lista2= mi_lista1[2:]
print(mi_lista2)

mi_lista2= mi_lista1[:2]
print(mi_lista2)

mi_lista2= mi_lista1[2:4]
print(mi_lista2)

mi_lista2= mi_lista1[4:2]
print(mi_lista2)

print("\nElimina elementos de la lista")
mi_lista1= [4,0,5,3,8]
mi_lista2= mi_lista1[:]

del mi_lista2[1]
print(mi_lista2)

mi_lista2= mi_lista1[:]
del mi_lista2[:]
print(mi_lista2)

mi_lista2= mi_lista1[:]
del mi_lista2[:2]
print(mi_lista2)

mi_lista2= mi_lista1[:]
del mi_lista2[2:]
print(mi_lista2)

mi_lista2= mi_lista1[:]
del mi_lista2[2:4]
print(mi_lista2)

print("\nOperadores in y not in")
mi_lista= [4,0,5,3,8]
print(2 in mi_lista)
print(2 not in mi_lista)