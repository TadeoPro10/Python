palabras= {"what":"que", "when":"cuando", "where":"donde", "who":"quien", "why":"porque"}

aciertos= 0

for palabra, traduccion in palabras.items():
    print(palabra) 
    traduccion_usuario= input("Escriba la traducción: ")

    if traduccion == traduccion_usuario:
        aciertos += 1

porcentaje= aciertos * 100 / len(palabras)
porcentaje= round(porcentaje, 1)

print("Usted sabe " + str(aciertos) + " palabras de un total de " + str(len(palabras)) + " (" + str(porcentaje) + "%)")