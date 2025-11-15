THC= {"OG Kush":"sativa", "KKK Kush":"indica", "Acapulco Gold":"indica", "Mango kush":"sativa", "Banana kush":"sativa"}

aciertos= 0


for palabra, tipo in THC.items():
    print(palabra) 
    traduccion_usuario= input("Escriba de que tipo es la marihuana: ")

    if  tipo== traduccion_usuario:
        aciertos += 1

porcentaje= aciertos * 100 / len(THC)
porcentaje= round(porcentaje, 1)

print("Usted sabe los " + str(aciertos) + " tipos de marihuna de un total de " + str(len(THC)) + " (" + str(porcentaje) + "%)")