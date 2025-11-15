def es_primo(numero):
    """
    Determina si un número es primo.
    Un número primo es aquel que solo es divisible por 1 y por sí mismo.
    
    Args:
        numero (int): El número a verificar
        
    Returns:
        bool: True si es primo, False si no lo es
    """
    # Los números menores o iguales a 1 no son primos
    if numero <= 1:
        return False
    
    # El 2 es el único número par primo
    if numero == 2:
        return True
    
    # Si es par y mayor que 2, no es primo
    if numero % 2 == 0:
        return False
    
    # Verificar divisibilidad solo con números impares hasta la raíz cuadrada
    for i in range(3, int(numero**0.5) + 1, 2):
        if numero % i == 0:
            return False
    
    return True


def main():
    """Función principal que interactúa con el usuario"""
    print("=== DETERMINADOR DE NÚMEROS PRIMOS ===")
    print("Este programa determina si un número es primo o no.\n")
    
    while True:
        try:
            # Solicitar número al usuario
            numero = int(input("Ingresa un número entero (o 0 para salir): "))
            
            # Opción para salir
            if numero == 0:
                print("¡Hasta luego!")
                break
            
            # Verificar si es primo
            if es_primo(numero):
                print(f"✅ {numero} SÍ es un número primo.\n")
            else:
                print(f"❌ {numero} NO es un número primo.\n")
                
        except ValueError:
            print("❌ Error: Por favor ingresa un número entero válido.\n")
        except KeyboardInterrupt:
            print("\n¡Hasta luego!")
            break


# Ejemplos de uso
def ejemplos():
    """Función que muestra ejemplos de números primos y no primos"""
    print("=== EJEMPLOS DE NÚMEROS PRIMOS ===")
    
    numeros_primos = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    numeros_no_primos = [1, 4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24]
    
    print("Números primos (primeros 15):")
    for num in numeros_primos:
        print(f"{num}", end=" ")
    print("\n")
    
    print("Números NO primos:")
    for num in numeros_no_primos:
        print(f"{num}", end=" ")
    print("\n")


if __name__ == "__main__":
    # Mostrar ejemplos
    ejemplos()
    
    # Ejecutar programa principal
    main()
