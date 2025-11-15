print ("Este programa calcula el THC (THC que pasa por su cuero con una gomita)")

gramos= input ("Por favor escriba la dosis que usted crea que haya consumido de THC: ")

cantidad= input ("Por favor, escriba la cantidad de gomitas que se comio: ")

THC= int(gramos) * int(cantidad) 
THC= round(THC, 1)

print("Tu nivel de THC es de: " + str(THC))

if THC < 10:
    print("Su nivel de THC es bajo")
elif THC > 20 and THC <=30:
    print("Su nivel de THC es normal")
elif THC >= 40 and THC <=100:
    print("Usted tiene mucho THC en el cuerpo, felicidades :)")
else:
    print("Usted tiene una cantidad extrema de THC, favor de llamar a consultas ._.")