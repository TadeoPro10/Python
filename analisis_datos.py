# ========================================
# EJERCICIO C: ANÁLISIS DE DATOS BÁSICO
# ========================================

# pylint: disable=import-error
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def crear_datos_ejemplo():
    """
    Función que crea un conjunto de datos de ejemplo con dos columnas numéricas.
    Simula datos de altura y peso de personas.
    """
    # Crear datos sintéticos usando numpy
    np.random.seed(42)  # Para que los datos sean reproducibles
    
    # Generar 50 datos de altura (150-190 cm) y peso (50-100 kg)
    altura = np.random.normal(170, 10, 50)  # Media 170, desviación 10
    peso = altura * 0.4 + np.random.normal(0, 5, 50)  # Relación aproximada altura-peso
    
    # Crear DataFrame de pandas
    datos = pd.DataFrame({
        'Altura_cm': altura,
        'Peso_kg': peso
    })
    
    # Redondear los valores para que se vean más realistas
    datos['Altura_cm'] = datos['Altura_cm'].round(1)
    datos['Peso_kg'] = datos['Peso_kg'].round(1)
    
    return datos

def guardar_csv(datos, nombre_archivo='datos_ejemplo.csv'):
    """
    Función que guarda los datos en un archivo CSV.
    """
    datos.to_csv(nombre_archivo, index=False)
    print(f"OK: Datos guardados en '{nombre_archivo}'")
    return nombre_archivo

def cargar_datos(nombre_archivo):
    """
    Función que carga los datos desde un archivo CSV.
    """
    try:
        datos = pd.read_csv(nombre_archivo)
        print(f"OK: Datos cargados desde '{nombre_archivo}'")
        print(f"Dimensiones: {datos.shape[0]} filas, {datos.shape[1]} columnas")
        return datos
    except FileNotFoundError:
        print(f"ERROR: No se encontro el archivo '{nombre_archivo}'")
        return None

def calcular_estadisticas(datos):
    """
    Función que calcula estadísticas básicas para cada columna numérica.
    """
    print("\n" + "="*50)
    print("ESTADISTICAS DESCRIPTIVAS")
    print("="*50)
    
    # Calcular estadísticas para cada columna
    for columna in datos.columns:
        if datos[columna].dtype in ['int64', 'float64']:  # Solo columnas numéricas
            print(f"\nColumna: {columna}")
            print(f"   - Media: {datos[columna].mean():.2f}")
            print(f"   - Mediana: {datos[columna].median():.2f}")
            print(f"   - Desviacion estandar: {datos[columna].std():.2f}")
            print(f"   - Minimo: {datos[columna].min():.2f}")
            print(f"   - Maximo: {datos[columna].max():.2f}")

def crear_grafica_dispersion(datos, columna_x, columna_y):
    """
    Función que crea una gráfica de dispersión entre dos columnas.
    """
    print(f"\nCreando grafica de dispersion: {columna_x} vs {columna_y}")
    
    # Configurar el estilo de la gráfica
    plt.figure(figsize=(10, 6))
    plt.style.use('seaborn-v0_8')  # Estilo más bonito
    
    # Crear el scatter plot
    plt.scatter(datos[columna_x], datos[columna_y], 
                alpha=0.7, s=60, c='steelblue', edgecolors='white', linewidth=1)
    
    # Personalizar la gráfica
    plt.xlabel(columna_x, fontsize=12, fontweight='bold')
    plt.ylabel(columna_y, fontsize=12, fontweight='bold')
    plt.title(f'Relación entre {columna_x} y {columna_y}', 
              fontsize=14, fontweight='bold', pad=20)
    
    # Agregar grid para mejor legibilidad
    plt.grid(True, alpha=0.3)
    
    # Agregar línea de tendencia
    z = np.polyfit(datos[columna_x], datos[columna_y], 1)
    p = np.poly1d(z)
    plt.plot(datos[columna_x], p(datos[columna_x]), 
             "r--", alpha=0.8, linewidth=2, label='Línea de tendencia')
    
    plt.legend()
    plt.tight_layout()
    
    # Mostrar la gráfica
    plt.show()
    
    # Calcular correlación
    correlacion = datos[columna_x].corr(datos[columna_y])
    print(f"Correlacion: {correlacion:.3f}")

def mostrar_resumen(datos):
    """
    Función que muestra un resumen general de los datos.
    """
    print("\n" + "="*50)
    print("RESUMEN GENERAL")
    print("="*50)
    print(f"Total de registros: {len(datos)}")
    print(f"Total de columnas: {len(datos.columns)}")
    print(f"Columnas: {list(datos.columns)}")
    
    print("\nPrimeras 5 filas:")
    print(datos.head())
    
    print("\nInformacion del DataFrame:")
    print(datos.info())

def main():
    """
    Función principal que ejecuta todo el análisis de datos.
    """
    print("INICIANDO ANALISIS DE DATOS BASICO")
    print("="*50)
    
    # Paso 1: Crear datos de ejemplo
    print("\n1. Creando datos de ejemplo...")
    datos = crear_datos_ejemplo()
    
    # Paso 2: Guardar en CSV
    print("\n2. Guardando datos en CSV...")
    archivo_csv = guardar_csv(datos)
    
    # Paso 3: Cargar datos desde CSV
    print("\n3. Cargando datos desde CSV...")
    datos_cargados = cargar_datos(archivo_csv)
    
    if datos_cargados is not None:
        # Paso 4: Mostrar resumen
        mostrar_resumen(datos_cargados)
        
        # Paso 5: Calcular estadísticas
        calcular_estadisticas(datos_cargados)
        
        # Paso 6: Crear gráfica de dispersión
        print("\n4. Creando grafica de dispersion...")
        crear_grafica_dispersion(datos_cargados, 'Altura_cm', 'Peso_kg')
        
        print("\nANALISIS COMPLETADO EXITOSAMENTE!")
    else:
        print("ERROR: No se pudieron cargar los datos. Terminando programa.")

# Ejecutar el programa si se llama directamente
if __name__ == "__main__":
    main()
