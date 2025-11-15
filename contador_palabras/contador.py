import re
from collections import Counter


class ContadorDePalabras:
    """
    Clase para contar palabras en textos y archivos.
    """
    
    def __init__(self):
        """Inicializa el contador de palabras."""
        self.texto = ""
        self.contador = Counter()
    
    def leer_archivo(self, archivo):
        """
        Lee el contenido de un archivo de texto.
        
        Args:
            archivo (str): Ruta del archivo a leer
            
        Returns:
            str: El contenido del archivo
            
        Raises:
            FileNotFoundError: Si el archivo no existe
            Exception: Si ocurre algún error al leer el archivo
        """
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                self.texto = f.read()
            return self.texto
        except FileNotFoundError:
            raise FileNotFoundError(f"No se pudo encontrar el archivo '{archivo}'")
        except Exception as e:
            raise Exception(f"Error al procesar el archivo: {e}")
    
    def contar_palabras(self, texto=None):
        """
        Cuenta las palabras en un texto dado.
        
        Args:
            texto (str, optional): El texto a analizar. Si no se proporciona,
                                  usa el texto cargado con leer_archivo()
        
        Returns:
            Counter: Un contador con las palabras y su frecuencia
        """
        # Usar el texto proporcionado o el texto de la instancia
        texto_a_procesar = texto if texto is not None else self.texto
        
        if not texto_a_procesar:
            return Counter()
        
        # Separar el contenido en palabras usando regex (más preciso)
        palabras = re.findall(r'\b\w+\b', texto_a_procesar.lower())  # Convertir a minúsculas para mejor conteo
        
        # Crear contador de palabras
        self.contador = Counter(palabras)
        return self.contador
    
    def obtener_estadisticas(self):
        """
        Obtiene estadísticas del texto analizado.
        
        Returns:
            dict: Diccionario con estadísticas del texto
        """
        if not self.contador:
            return {}
        
        total_palabras = len(list(self.contador.elements()))
        palabras_unicas = len(self.contador)
        palabra_mas_frecuente = self.contador.most_common(1)[0] if self.contador else ("", 0)
        
        return {
            'total_palabras': total_palabras,
            'palabras_unicas': palabras_unicas,
            'palabra_mas_frecuente': palabra_mas_frecuente[0],
            'frecuencia_maxima': palabra_mas_frecuente[1]
        }
    
    def mostrar_resultados(self, top_n=10):
        """
        Muestra los resultados del análisis de palabras.
        
        Args:
            top_n (int): Número de palabras más frecuentes a mostrar
        """
        if not self.contador:
            print("No hay palabras para mostrar. Ejecuta contar_palabras() primero.")
            return
        
        estadisticas = self.obtener_estadisticas()
        
        print(f"El archivo tiene {estadisticas['total_palabras']} peliculas.")
        
        # Mostrar las N palabras más frecuentes y su conteo
        print(f"\nLas {top_n} peliculas más vistas:")
        for palabra, cantidad in self.contador.most_common(top_n):
            print(f"'{palabra}': {cantidad}")
        
        # Mostrar las N palabras menos frecuentes (todas las que aparecen 1 vez)
        print(f"\nLas {top_n} peliculas menos vistas:")
        palabras_raras = [palabra for palabra, cantidad in self.contador.items() if cantidad == 1][:top_n]
        for palabra in palabras_raras:
            print(f"'{palabra}': 1")
        
        # Mostrar estadísticas adicionales
        print(f"\nEstadísticas:")
        print(f"Total de peliculas mas vistas: {estadisticas['palabras_unicas']}")
        print(f"Pelicula más pedida: '{estadisticas['palabra_mas_frecuente']}'")
    
    def analizar_archivo(self, archivo):
        """
        Analiza un archivo de texto completo: lo lee, cuenta las palabras y muestra resultados.
        
        Args:
            archivo (str): Ruta del archivo a analizar
        """
        try:
            # Leer el archivo
            self.leer_archivo(archivo)
            
            # Contar palabras
            self.contar_palabras()
            
            # Mostrar resultados
            self.mostrar_resultados()
            
        except (FileNotFoundError, Exception) as e:
            print(str(e))


if __name__ == "__main__":
    # Crear una instancia del contador
    contador = ContadorDePalabras()
    
    # Pedir al usuario la ruta de un archivo de texto
    archivo = input("Ingrese la pelicula XXX que deseea llevar: ")
    
    # Analizar el archivo
    contador.analizar_archivo(archivo)
