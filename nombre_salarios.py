n = int(input("Ingrese la cantidad de datos: "))

acumulador = 0

for i in range(1, n + 1):
    
    dato = float(input(f"Ingrese el dato {i}: "))

    acumulador += dato

prom = acumulador / n

print(f"El promedio es: {prom}")



def main():
   
    lista = [None] * 200  
    
    print("Ingrese los nombres (enter en blanco para terminar):")
    
    cant = 0
    
    nombre = input().strip()
    
    while nombre != "":
        
        cant += 1
        
        lista[cant-1] = nombre 
        
        while True:
        
            nombre = input().strip()
            
            se_repite = False
            
            for i in range(cant):
                if nombre == lista[i]:
                    se_repite = True
                    break
            
            if not se_repite:
                break
            else:
                print("Nombre repetido. Ingrese otro nombre:")
    
    for i in range(cant):
        
        pos_menor = i
        for j in range(i + 1, cant):
            if lista[j] < lista[pos_menor]:
                pos_menor = j
        
        aux = lista[i]
        lista[i] = lista[pos_menor]
        lista[pos_menor] = aux
    
    print("La lista ordenada es:")
       
    for i in range(cant):
        print(" ", lista[i])

if __name__ == "__main__":
    main()