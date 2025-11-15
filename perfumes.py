perfumes=  {"Chanel N°5": "floral", "Dior Sauvage": "amaderado", "Jo Malone Wood Sage & Sea Salt": "aromatico","Yves Saint Laurent Black Opium": "oriental","Creed Aventus": "frutal"}

aciertos= 0


for palabra, tipo in perfumes.items():
    print(palabra) 
    traduccion_usuario= input("Escriba que tipo de esencia contiene los perfumes: ")

    if  tipo== traduccion_usuario:
        aciertos += 1

porcentaje= aciertos * 100 / len(perfumes)
porcentaje= round(porcentaje, 1)

print("Usted sabe los " + str(aciertos) + " tipos de esencia de " + str(len(perfumes)) + " (" + str(porcentaje) + "%)")