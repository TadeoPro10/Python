n = int(input("Ingrese la cantidad de datos: "))

acumulador = 0

for i in range(1, n + 1):
    
    dato = float(input(f"Ingrese el dato {i}: "))

    acumulador += dato

prom = acumulador / n

print(f"El promedio es: {prom}")