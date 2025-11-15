iteracion= 0

while True:
    print("Iteracion: "  + str(iteracion))
    iteracion+= 1

    if iteracion < 5:
        continue

    print("Mensaje 1")

    if iteracion >= 10:
        break

    print("Mensaje 2") 
