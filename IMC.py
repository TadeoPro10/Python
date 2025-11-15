print("Este programa calcula el IMC (Indice de masa corporal) en adultos.")

while True:
    edad= int(input("Escriba su edad (escriba -1 para salir del programa): "))
    if edad == -1:
        break
    elif edad < 18:
        print("Esta calculadora solo calcula el IMC para adultos")

    else:
        peso= input("Por favor escriba su peso (en kilogramos): ")
        estatura= input("por favor escriba su altura (en metros): ")

        peso= float(peso)
        estatura= float(estatura)

        imc= peso / estatura ** 2
        imc= round(imc, 1)

        print("Su IMC es: " + str(imc))

        if imc < 18.5:
            print("Usted tiene un peso bajo")
        elif imc >= 18.5 and imc <= 24.9:
            print("Usted tiene un peso normal")
        elif imc >= 25.0 and imc <= 29.9:
            print("Usted tiene sobrepeso")
        else:
            print("Usted tiene obesidad")

print("Gracias!")