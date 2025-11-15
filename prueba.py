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