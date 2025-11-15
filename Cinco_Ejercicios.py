def duplicados(arr):

    if not arr or len(arr) == 1:
        return []
    
    frecuencia = {}
    for num in arr:
        frecuencia[num] = frecuencia.get(num, 0) + 1
    
    resultado = [num for num, count in frecuencia.items() if count == 2]
    
    return resultado

if __name__ == "__main__":
    
    caso1 = [4, 3, 2, 7, 8, 2, 3, 1]
    resultado1 = duplicados(caso1)
    print(caso1)
    print (resultado1)
    print()
    
   
    caso2 = [1, 1, 2]
    resultado2 = duplicados(caso2)
    print(caso2)
    print(resultado2)
    print()
    
    
    caso3= [1]
    resultado3 = duplicados(caso3)
    print(caso3)
    print(resultado3)
    print()

    print("Fin del Primer Algoritmo");


def cadena_inversa():

    cadena = input("Ingresa una cadena de texto: ")
    
    cadena_invertida = cadena[::-1]
    
    es_palindromo = cadena.lower() == cadena_invertida.lower()
    
    # Mostrar resultados
    print(f"\nCadena original: {cadena}")
    print(f"Cadena invertida: {cadena_invertida}")
    print(f"¿Es palíndromo? {'Verdadero' if es_palindromo else 'Falso'}")
    
    return cadena_invertida, es_palindromo

# Pruebas solicitadas
print("=== PRUEBAS DE PALABRAS ===\n")

Palabras = [
    "galleta", "procesador", "vehículo",
    "rotor", "sometemos", "reconocer"
]

for caso in Palabras:
    print(f"Probando: {caso}")
    resultado, palindromo = cadena_inversa()
    print("-" * 30)

    print("Fin del Segundo Algoritmo");



from datetime import datetime

def calcular_edad():
    while True:
        fecha_nac = input("Ingrese fecha de nacimiento (DD-MM-AA): ")
        
        try:
            fecha = datetime.strptime(fecha_nac, "%d-%m-%y")
            if fecha.year < 1900:
                print("Error: El año debe ser mayor a 1900")
                continue
            
            if fecha.day == 29 and fecha.month == 2:
                print("Error: Fecha 29 de febrero no válida")
                continue
            
            hoy = datetime.now()
            edad = hoy.year - fecha.year
            
            if (hoy.month, hoy.day) < (fecha.month, fecha.day):
                edad -= 1
                cumplio = "No"
            else:
                cumplio = "Sí"
            
            print(f"Edad calculada: {edad} años")
            print(f"¿Ya cumplió años este año? {cumplio}")
            return edad
            
        except ValueError:
            print("Error: Formato de fecha inválido")

if __name__ == "__main__":
    calcular_edad()

    print("Fin del Tercer Algoritmo");

def dispensar_billetes(monto):
    # Inicializar inventario con 10 billetes de cada denominación
    inventario = {1000: 10, 500: 10, 200: 10, 100: 10, 50: 10, 20: 10}
    
    # Verificar si el monto es válido
    if monto <= 0 or monto % 10 != 0:
        return "Monto inválido"
    
    # Ordenar denominaciones de mayor a menor
    denominaciones = sorted(inventario.keys(), reverse=True)
    billetes_a_entregar = {}
    
    # Calcular la cantidad de billetes necesarios para cada denominación
    for denom in denominaciones:
        if monto >= denom:
            cantidad = min(monto // denom, inventario[denom])
            billetes_a_entregar[denom] = cantidad
            monto -= cantidad * denom
            inventario[denom] -= cantidad
    
    # Si no se pudo dispensar el monto completo
    if monto != 0:
        return "No se puede dispensar el monto solicitado"
    
    # Mostrar billetes a entregar
    resultado = "Billetes dispensados:\n"
    for denom, cantidad in sorted(billetes_a_entregar.items(), reverse=True):
        if cantidad > 0:
            resultado += f"{cantidad} billete(s) de ${denom}\n"
    
    # Mostrar inventario actualizado
    resultado += "\nInventario restante:\n"
    for denom in sorted(inventario.keys(), reverse=True):
        resultado += f"${denom}: {inventario[denom]} billete(s)\n"
    
    return resultado

# Ejemplo de uso
print(dispensar_billetes(5000))

print("Fin del Cuarto Algoritmo");

import re
productos = {'A1': 15,  'A2': 10, 'B1': 20, 'B2': 25}

def es_moneda_valida(valor):
    return valor in [1, 2, 5, 10, 20]

def es_producto_valido(codigo):
    if re.match(r'^[A-Z]\d$', codigo) and codigo in productos:
        return True
    return False

def main():
    saldo = 0
    while True:
        entrada = input().strip().upper()
        if entrada == 'PARA':
            print("Apagando la máquina. ¡Hasta pronto!")
            break
        elif entrada == 'RETIRAR':
            print(f"Devolviendo {saldo} pesos.")
            saldo = 0
        elif entrada.isdigit():
            valor = int(entrada)
            if es_moneda_valida(valor):
                saldo += valor
                print(f"Importe actual: {saldo} pesos.")
            else:
                print("Moneda no aceptada.")
        elif es_producto_valido(entrada):
            precio = productos[entrada]
            if saldo >= precio:
                cambio = saldo - precio
                print(f"Dispensando {entrada}. Cambio: {cambio} pesos.")
                saldo = 0
            else:
                print("Importe insuficiente.")
        else:
            print("Comando inválido.")

if __name__ == "__main__":
    main()