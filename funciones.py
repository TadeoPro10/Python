print("\nFunción y variable con el mismo nombre")
def suma():
    pass
suma= 10

#suma()

print("\nFunción sin parámetros")
def mi_funcion1():
    print("Hola desde función")

mi_funcion1()

print("\nFunción con parámetros")
def mi_funcion2(mensaje1, mensaje2):
    print(mensaje1, mensaje2)

mi_funcion2("Hola", "desde función")

print("\nParámetro con valor por default")
def mi_funcion3(mensaje1, mensaje2="desde funcion3"):
    print(mensaje1, mensaje2)

mi_funcion3("Hola")
mi_funcion3("Hola","desde Python")

print("\nFunción con parámetros")
def mi_funcion4(mensaje1, mensaje2):
    print(mensaje1, mensaje2)

mi_funcion4(mensaje2="Hola", mensaje1="desde Python")
mi_funcion4("Hola", mensaje2="desde Python")

print("\nMensaje nuevo para probar funciones (no se me ocurrre algo mas)")
def mi_funcion5(mensaje1, mensaje2):
    print(mensaje1, mensaje2)

mi_funcion5("Buenas noches", "estoy cansado")


print("\nEstoy cansado para seguir pensando")
def mi_funcion6(mensaje1, mensaje2="tengo buena marihuana"):
    print(mensaje1, mensaje2)

mi_funcion6("Soy Tadeo y", "tengo un pitote")

print("\nSigosin pensar el nombre de las funciones")
def mi_funcion7(mensaje1, mensaje2):
    print(mensaje1, mensaje2)

mi_funcion7("Deberia comer mas", ", pero luego tengo mucho apetito")    

print("\nFuncion tazos (ya pense en un nombre)")
def mi_funcion8(mensaje1, mensaje2, mensaje3):
    print(mensaje1, mensaje2, mensaje3)

mi_funcion8("una vez un niño", "me gano todos mis tazos", "y le termine danto un palazo :)")    