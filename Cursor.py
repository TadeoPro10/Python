print("Hola, Cursor")

# Este bucle imprime los números del 0 al 4 en la consola
for i in range(5):
    print(i)

print("\n" + "="*50)
print("EJEMPLOS DE LECTURA DE ARCHIVOS EN PYTHON")
print("="*50)

# 1. MÉTODO BÁSICO - Abrir y leer todo el contenido
print("\n1. Método básico - Leer todo el archivo:")
try:
    with open("ejemplo.txt", "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
        print("Contenido completo:")
        print(contenido)
except FileNotFoundError:
    print("El archivo 'ejemplo.txt' no existe")

# 2. LEER LÍNEA POR LÍNEA
print("\n2. Leer línea por línea:")
try:
    with open("ejemplo.txt", "r", encoding="utf-8") as archivo:
        for numero_linea, linea in enumerate(archivo, 1):
            print(f"Línea {numero_linea}: {linea.strip()}")
except FileNotFoundError:
    print("El archivo 'ejemplo.txt' no existe")

# 3. LEER TODAS LAS LÍNEAS EN UNA LISTA
print("\n3. Leer todas las líneas en una lista:")
try:
    with open("ejemplo.txt", "r", encoding="utf-8") as archivo:
        lineas = archivo.readlines()
        print(f"Total de líneas: {len(lineas)}")
        for i, linea in enumerate(lineas):
            print(f"Línea {i+1}: {linea.strip()}")
except FileNotFoundError:
    print("El archivo 'ejemplo.txt' no existe")

# 4. LEER SOLO LAS PRIMERAS N LÍNEAS
print("\n4. Leer solo las primeras 3 líneas:")
try:
    with open("ejemplo.txt", "r", encoding="utf-8") as archivo:
        for i in range(3):
            linea = archivo.readline()
            if linea:  # Si la línea no está vacía
                print(f"Línea {i+1}: {linea.strip()}")
            else:
                print("No hay más líneas")
                break
except FileNotFoundError:
    print("El archivo 'ejemplo.txt' no existe")

# 5. MÉTODO TRADICIONAL (sin 'with')
print("\n5. Método tradicional (sin 'with'):")
try:
    archivo = open("ejemplo.txt", "r", encoding="utf-8")
    contenido = archivo.read()
    print("Contenido:")
    print(contenido)
    archivo.close()  # ¡IMPORTANTE! Siempre cerrar el archivo
except FileNotFoundError:
    print("El archivo 'ejemplo.txt' no existe")
except Exception as e:
    print(f"Error: {e}")
    if 'archivo' in locals():
        archivo.close()

# 6. CREAR UN ARCHIVO DE EJEMPLO PARA PROBAR
print("\n6. Creando archivo de ejemplo...")
with open("ejemplo.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Esta es la primera línea\n")
    archivo.write("Esta es la segunda línea\n")
    archivo.write("Esta es la tercera línea\n")
    archivo.write("Línea con números: 12345\n")
    archivo.write("Última línea del archivo")

print("Archivo 'ejemplo.txt' creado exitosamente!")

# Ahora leemos el archivo que acabamos de crear
print("\n7. Leyendo el archivo recién creado:")
with open("ejemplo.txt", "r", encoding="utf-8") as archivo:
    print("Contenido del archivo:")
    print("-" * 30)
    for numero, linea in enumerate(archivo, 1):
        print(f"{numero}: {linea.strip()}")
    print("-" * 30)

print("\n" + "="*50)
print("CÓMO CERRAR ARCHIVOS EN PYTHON")
print("="*50)

# 1. MÉTODO AUTOMÁTICO (RECOMENDADO) - con 'with'
print("\n1. Método automático con 'with' (RECOMENDADO):")
print("   - El archivo se cierra automáticamente")
print("   - Más seguro, no puedes olvidarte de cerrarlo")
print("   - Se cierra incluso si hay errores")

with open("ejemplo.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()
    print("   - Leyendo archivo...")
    print(f"   - Caracteres leídos: {len(contenido)}")
# El archivo se cierra automáticamente aquí
print("   - Archivo cerrado automáticamente ✓")

# 2. MÉTODO MANUAL - con close()
print("\n2. Método manual con close():")
print("   - Debes cerrar manualmente el archivo")
print("   - ¡PELIGRO! Si olvidas cerrarlo, puede causar problemas")

archivo = open("ejemplo.txt", "r", encoding="utf-8")
contenido = archivo.read()
print("   - Leyendo archivo...")
print(f"   - Caracteres leídos: {len(contenido)}")
archivo.close()  # ¡IMPORTANTE cerrar manualmente!
print("   - Archivo cerrado manualmente ✓")

# 3. MÉTODO SEGURO con try-finally
print("\n3. Método seguro con try-finally:")
print("   - Se cierra siempre, incluso si hay errores")
print("   - Más verboso pero muy seguro")

archivo = open("ejemplo.txt", "r", encoding="utf-8")
try:
    contenido = archivo.read()
    print("   - Leyendo archivo...")
    print(f"   - Caracteres leídos: {len(contenido)}")
    # Simular un posible error
    # raise Exception("Error simulado")
finally:
    archivo.close()  # Se ejecuta siempre
    print("   - Archivo cerrado con try-finally ✓")

# 4. VERIFICAR SI UN ARCHIVO ESTÁ CERRADO
print("\n4. Verificar si un archivo está cerrado:")
archivo = open("ejemplo.txt", "r", encoding="utf-8")
print(f"   - Archivo abierto: {not archivo.closed}")
archivo.close()
print(f"   - Archivo cerrado: {archivo.closed}")

# 5. EJEMPLO DE QUÉ PASA SI NO CIERRAS UN ARCHIVO
print("\n5. Ejemplo de múltiples archivos abiertos:")
print("   - Abriendo varios archivos...")

archivos_abiertos = []
for i in range(3):
    archivo = open("ejemplo.txt", "r", encoding="utf-8")
    archivos_abiertos.append(archivo)
    print(f"   - Archivo {i+1} abierto")

print(f"   - Total de archivos abiertos: {len(archivos_abiertos)}")

# Cerrar todos los archivos
for i, archivo in enumerate(archivos_abiertos):
    archivo.close()
    print(f"   - Archivo {i+1} cerrado")

print("   - Todos los archivos cerrados ✓")

# 6. BUENAS PRÁCTICAS
print("\n6. BUENAS PRÁCTICAS:")
print("   ✓ SIEMPRE usa 'with' cuando sea posible")
print("   ✓ Si usas open() manual, SIEMPRE llama a close()")
print("   ✓ Usa try-finally para casos complejos")
print("   ✓ Verifica archivo.closed si es necesario")
print("   ✗ NUNCA dejes archivos abiertos sin cerrar")

print("\n" + "="*50)
print("RESUMEN: Usa 'with' para apertura automática de archivos")
print("="*50)