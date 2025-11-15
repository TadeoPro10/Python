mi_lista= [4,2,0,1,5]

print("\nContenido de la lista")
print(mi_lista)

print("\nObtiene el tamaño de la lista")
print(len(mi_lista))

print("\nLee elementos de la lista usando índices")
print(mi_lista[0])
print(mi_lista[1])

print("\nLee elementos de la lista usando índices negativos")
print(mi_lista[-1])
print(mi_lista[-2])

print("\nModifica el elemento con índice 1")
mi_lista[1]= 3
print(mi_lista)

print("\nAgrega un elemento al final de la lista")
mi_lista.append(7)
print(mi_lista)

print("\nInserta un elemento en la lista en el indice 3")
mi_lista.insert(3,8)
print(mi_lista)

print("\nElimina un elemento de la lista usando el índice 2")
del mi_lista[2]
print(mi_lista)

print("\nOrdena los elementos de la lista")
mi_lista.sort()
print(mi_lista)

print("\nInvierte el orden de los elementos de la lista")
mi_lista.reverse()
print(mi_lista)

print("\nImprime cada elemento de la lista")
for elemento in mi_lista:
    print(elemento)