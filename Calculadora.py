# Calculadora Simple
# Programa que permite realizar operaciones básicas hasta que el usuario escriba "salir"

def suma(a, b):
    """Realiza la suma de dos números"""
    return a + b

def resta(a, b):
    """Realiza la resta de dos números"""
    return a - b

def multiplicacion(a, b):
    """Realiza la multiplicación de dos números"""
    return a * b

def division(a, b):
    """Realiza la división de dos números con manejo de división por cero"""
    if b == 0:
        raise ValueError("Error: No se puede dividir por cero")
    return a / b

def obtener_numeros():
    """Solicita dos números al usuario con validación"""
    while True:
        try:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
            return num1, num2
        except ValueError:
            print("Error: Por favor ingresa números válidos")

def realizar_operacion(operacion, num1, num2):
    """Realiza la operación seleccionada usando un diccionario de funciones"""
    operaciones = {
        'suma': suma,
        'resta': resta,
        'multiplicacion': multiplicacion,
        'division': division
    }
    
    if operacion in operaciones:
        try:
            resultado = operaciones[operacion](num1, num2)
            return resultado
        except ValueError as e:
            return str(e)
    else:
        return "Error: Operación no válida"

def main():
    """
    Función principal que contiene el loop de la calculadora
    """
    print("=== CALCULADORA SIMPLE ===")
    print("Operaciones disponibles: suma, resta, multiplicacion, division")
    print("Escribe 'salir' para terminar el programa")
    print("-" * 40)
    
    while True:
        # Pedir operación al usuario
        operacion = input("\nIngresa la operación (suma/resta/multiplicacion/division/salir): ").lower().strip()
        
        # Verificar si el usuario quiere salir
        if operacion == "salir":
            print("¡Hasta luego! Gracias por usar la calculadora.")
            break
        
        # Validar que la operación sea válida
        operaciones_validas = ['suma', 'resta', 'multiplicacion', 'division']
        if operacion not in operaciones_validas:
            print("Error: Operación no válida. Por favor elige una de las opciones disponibles.")
            continue
        
        # Obtener los números del usuario
        print(f"\nOperación seleccionada: {operacion}")
        num1, num2 = obtener_numeros()
        
        # Realizar la operación y mostrar el resultado
        resultado = realizar_operacion(operacion, num1, num2)
        
        # Mostrar el resultado
        if isinstance(resultado, str) and resultado.startswith("Error"):
            print(f"\n[ERROR] {resultado}")
        else:
            print(f"\n[RESULTADO] {num1} {operacion} {num2} = {resultado}")
        
        print("-" * 40)

if __name__ == "__main__":
    main()
