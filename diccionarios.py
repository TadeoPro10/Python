print("\nDiccionario vacío")
mi_diccionario= {}
print(mi_diccionario)

print("\nDiccionario con elementos")
mi_diccionario= {'Monday':'Lunes', 'Tuesday':'Martes', 'Wednesday': "Miercoles"}
print(mi_diccionario)

print("\nLectura de elementos usando llaves")
print(mi_diccionario['Monday'])
print(mi_diccionario['Tuesday'])
print(mi_diccionario['Wednesday'])

print("\nNúmero de elemetos con la función len()")
print(len(mi_diccionario))

print("\nOperadores in y not in")
print('Monday' in mi_diccionario)
print('Monday' not in mi_diccionario)

print("\nIteraciones con el metodo keys()")
for palabra in mi_diccionario.keys():
    print(palabra)

print("\nIteracione con el metodo values()")
for traduccion in mi_diccionario.values():
    print(traduccion)

print("\nIteraciones con el método items()")
for palabra, traduccion in mi_diccionario.items():
    print("key: " + palabra)
    print("value: " + traduccion)

print("\nOrdenamiento función sorted()")
for palabra in sorted(mi_diccionario.keys()):
    print(palabra)

print("\nCreación o modificación de elemento usando llaves")
mi_diccionario["Thursday"]= "Jueves"
print(mi_diccionario)

print("\nCreación de elementos con el método update()")
mi_diccionario.update({"Friday":"Viernes"})
print(mi_diccionario)

print("\nEliminación de elementos con la instrucción del")
del mi_diccionario["Thursday"]
print(mi_diccionario)

print("\nEliminación del último elemento con el método popitem()")
mi_diccionario.popitem()
print(mi_diccionario)