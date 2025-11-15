print("\nShadowing")
def mi_funcion1():
	mi_variable= 3
	print(mi_variable)   
      
mi_variable= 5		
mi_funcion1()
print(mi_variable)

print("\nModificación de variable externa (global) desde funcion")
def mi_funcion2():
    global mi_variable
    mi_variable= 3
    print(mi_variable)

mi_variable= 5		
mi_funcion2()
print(mi_variable)

print("\nModificación de variables literales desde funciones")
def mi_funcion3(mi_numero):
    print(mi_numero)
    mi_numero= 8
    print(mi_numero)

mi_numero= 5	
mi_funcion3(mi_numero)
print(mi_numero)

print("\nModificación de listas desde funciones")
def mi_funcion(mi_lista):
    print(mi_lista)
    mi_lista.append(4)
    print(mi_lista)

mi_lista= [1,2,3]	
mi_funcion(mi_lista)
print(mi_lista)


#Esto es lo mas divertido del mundo me expreso libre :)

print("\nMetodo (Shadowing) con toque ;)")
def mi_funcion1():
	mi_variable= "Me gustaria tener todo en la vida"
	print(mi_variable)   
      
mi_variable= "Pero la vida es incierta."		
mi_funcion1()
print(mi_variable)


print("\nModificación de variable externa (global) desde funcion con un toque;)")
def mi_funcion2():
    global mi_variable
    mi_variable= "me gustan los perros"
    print(mi_variable)

mi_variable= "pero prefiero a los gatos"	
mi_funcion2()
print(mi_variable)

print("\nModificación de variables literales desde funciones con un toque")
def mi_funcion3(mi_numero):
    print(mi_numero)
    mi_numero= "siempre y cuando tengas una lata de atún en la mano"
    print(mi_numero)

mi_numero= "los gatos son muy calmados y amables"	
mi_funcion3(mi_numero)
print(mi_numero)


print("\nQue es lo que quiere de ragalo Tadeo ;)")
def mi_funcion(mi_lista):
    print(mi_lista)
    mi_lista.append("armazon de lentes")
    print(mi_lista)

mi_lista= ["Perfumes","Tatuaje","Marihuana"]	
mi_funcion(mi_lista)
print(mi_lista)


#Esto es ddivertido =)

print("\nMetodo (Shadowing) frase de la noche ;)")
def mi_funcion1():
	mi_variable= "A veces un gancho al higado, hace una vida mas calamada."
	print(mi_variable)   
      
mi_variable= "Frase de un señor machista."		
mi_funcion1()
print(mi_variable)

print("\nModificación de variable externa (global) FACTOS ;)")
def mi_funcion2():
    global mi_variable
    mi_variable= "Fumar marihuana esta bien siempre y cuando tengas una meta =)."
    print(mi_variable)

mi_variable= "Solo justifico mi adiccion"	
mi_funcion2()
print(mi_variable)

print("\nModificación de variables literales")
def mi_funcion3(mi_numero):
    print(mi_numero)
    mi_numero= "*_*"
    print(mi_numero)

mi_numero= ".!."	
mi_funcion3(mi_numero)
print(mi_numero)


print("\nQue es lo que mas quiere Tadeo ;)")
def mi_funcion(mi_lista):
    print(mi_lista)
    mi_lista.append("Paz en el presente")
    print(mi_lista)

mi_lista= ["Bondad en el amor","Fuerza ante la debilidad","Sinceridad sin importar las consecuencias"]	
mi_funcion(mi_lista)
print(mi_lista)