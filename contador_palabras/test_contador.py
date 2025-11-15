import unittest
from collections import Counter
from contador import ContadorDePalabras


class TestContadorDePalabras(unittest.TestCase):
    """Tests para la clase ContadorDePalabras"""
    
    def setUp(self):
        """Configuración inicial para cada test."""
        self.contador = ContadorDePalabras()
    
    def test_texto_simple(self):
        """Test con un texto simple y conocido"""
        texto = "hola mundo hola python"
        resultado = self.contador.contar_palabras(texto)
        
        # Verificar que las palabras se cuentan correctamente
        self.assertEqual(resultado['hola'], 2)
        self.assertEqual(resultado['mundo'], 1)
        self.assertEqual(resultado['python'], 1)
        
        # Verificar el total de palabras únicas
        self.assertEqual(len(resultado), 3)
    
    def test_texto_con_mayusculas_minusculas(self):
        """Test que verifica que la función convierte a minúsculas"""
        texto = "HOLA mundo Hola MUNDO"
        resultado = self.contador.contar_palabras(texto)
        
        # Todas las palabras deberían estar en minúsculas
        self.assertEqual(resultado['hola'], 2)
        self.assertEqual(resultado['mundo'], 2)
        
        # No debería haber palabras con mayúsculas
        self.assertNotIn('HOLA', resultado)
        self.assertNotIn('MUNDO', resultado)
    
    def test_texto_vacio(self):
        """Test con texto vacío"""
        texto = ""
        resultado = self.contador.contar_palabras(texto)
        
        # Debería devolver un contador vacío
        self.assertEqual(len(resultado), 0)
        self.assertIsInstance(resultado, Counter)
    
    def test_texto_solo_espacios(self):
        """Test con texto que solo contiene espacios"""
        texto = "   \t\n   "
        resultado = self.contador.contar_palabras(texto)
        
        # Debería devolver un contador vacío
        self.assertEqual(len(resultado), 0)
    
    def test_texto_con_puntuacion(self):
        """Test con texto que contiene puntuación"""
        texto = "¡Hola! ¿Cómo estás? Bien, gracias."
        resultado = self.contador.contar_palabras(texto)
        
        # Solo debería contar las palabras, ignorando la puntuación
        self.assertEqual(resultado['hola'], 1)
        self.assertEqual(resultado['cómo'], 1)
        self.assertEqual(resultado['estás'], 1)
        self.assertEqual(resultado['bien'], 1)
        self.assertEqual(resultado['gracias'], 1)
        
        # No debería incluir signos de puntuación
        self.assertNotIn('¡', resultado)
        self.assertNotIn('!', resultado)
        self.assertNotIn('?', resultado)
    
    def test_texto_con_numeros(self):
        """Test con texto que contiene números"""
        texto = "Tengo 3 gatos y 2 perros"
        resultado = self.contador.contar_palabras(texto)
        
        # Debería incluir números como palabras
        self.assertEqual(resultado['3'], 1)
        self.assertEqual(resultado['2'], 1)
        self.assertEqual(resultado['tengo'], 1)
        self.assertEqual(resultado['gatos'], 1)
        self.assertEqual(resultado['y'], 1)
        self.assertEqual(resultado['perros'], 1)
    
    def test_texto_con_caracteres_especiales(self):
        """Test con caracteres especiales y símbolos"""
        texto = "El precio es $100 dólares & incluye envío gratis"
        resultado = self.contador.contar_palabras(texto)
        
        # Debería contar solo las palabras válidas
        self.assertEqual(resultado['el'], 1)
        self.assertEqual(resultado['precio'], 1)
        self.assertEqual(resultado['es'], 1)
        self.assertEqual(resultado['100'], 1)
        self.assertEqual(resultado['dólares'], 1)
        self.assertEqual(resultado['incluye'], 1)
        self.assertEqual(resultado['envío'], 1)
        self.assertEqual(resultado['gratis'], 1)
        
        # No debería incluir símbolos
        self.assertNotIn('$', resultado)
        self.assertNotIn('&', resultado)
    
    def test_texto_con_palabras_repetidas(self):
        """Test con muchas palabras repetidas"""
        texto = "python python python es genial python es genial python"
        resultado = self.contador.contar_palabras(texto)
        
        # Verificar conteos correctos
        self.assertEqual(resultado['python'], 5)
        self.assertEqual(resultado['es'], 2)
        self.assertEqual(resultado['genial'], 2)
        
        # Verificar orden de frecuencia
        mas_comunes = resultado.most_common()
        self.assertEqual(mas_comunes[0], ('python', 5))
        self.assertEqual(mas_comunes[1], ('es', 2))
        self.assertEqual(mas_comunes[2], ('genial', 2))
    
    def test_texto_con_guiones_y_apostrofes(self):
        """Test con guiones y apostrofes en palabras"""
        texto = "es una palabra-compuesta y también una palabra'con apostrofe"
        resultado = self.contador.contar_palabras(texto)
        
        # Las palabras con guiones y apostrofes se deberían dividir
        self.assertEqual(resultado['es'], 1)
        self.assertEqual(resultado['una'], 2)
        self.assertEqual(resultado['palabra'], 2)  # Aparece 2 veces: en "palabra-compuesta" y "palabra'con"
        self.assertEqual(resultado['compuesta'], 1)
        self.assertEqual(resultado['y'], 1)
        self.assertEqual(resultado['también'], 1)
        self.assertEqual(resultado['con'], 1)
        self.assertEqual(resultado['apostrofe'], 1)
    
    def test_texto_multilinea(self):
        """Test con texto de múltiples líneas"""
        texto = """Esta es la primera línea
        Esta es la segunda línea
        Y esta es la tercera línea"""
        resultado = self.contador.contar_palabras(texto)
        
        # Verificar conteos
        self.assertEqual(resultado['esta'], 3)
        self.assertEqual(resultado['es'], 3)
        self.assertEqual(resultado['la'], 3)
        self.assertEqual(resultado['primera'], 1)
        self.assertEqual(resultado['segunda'], 1)
        self.assertEqual(resultado['tercera'], 1)
    
    def test_tipo_retorno(self):
        """Test que verifica que la función retorna un Counter"""
        texto = "test texto"
        resultado = self.contador.contar_palabras(texto)
        
        # Verificar que es una instancia de Counter
        self.assertIsInstance(resultado, Counter)
        
        # Verificar que tiene los métodos de Counter
        self.assertTrue(hasattr(resultado, 'most_common'))
        self.assertTrue(hasattr(resultado, 'elements'))
        self.assertTrue(hasattr(resultado, 'items'))
    
    def test_palabras_con_acentos(self):
        """Test con palabras que tienen acentos"""
        texto = "niño mamá papá corazón"
        resultado = self.contador.contar_palabras(texto)
        
        # Verificar que cuenta correctamente las palabras con acentos
        self.assertEqual(resultado['niño'], 1)
        self.assertEqual(resultado['mamá'], 1)
        self.assertEqual(resultado['papá'], 1)
        self.assertEqual(resultado['corazón'], 1)
    
    def test_metodo_leer_archivo(self):
        """Test del método leer_archivo"""
        # Crear un archivo temporal para el test
        import tempfile
        import os
        
        texto_test = "Este es un texto de prueba para el test"
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write(texto_test)
            archivo_temp = f.name
        
        try:
            # Test leer archivo
            resultado = self.contador.leer_archivo(archivo_temp)
            self.assertEqual(resultado, texto_test)
            self.assertEqual(self.contador.texto, texto_test)
            
        finally:
            # Limpiar archivo temporal
            os.unlink(archivo_temp)
    
    def test_metodo_leer_archivo_inexistente(self):
        """Test del método leer_archivo con archivo inexistente"""
        with self.assertRaises(FileNotFoundError):
            self.contador.leer_archivo("archivo_que_no_existe.txt")
    
    def test_contar_palabras_sin_texto(self):
        """Test del método contar_palabras sin texto cargado"""
        resultado = self.contador.contar_palabras()
        self.assertEqual(len(resultado), 0)
        self.assertIsInstance(resultado, Counter)
    
    def test_contar_palabras_con_texto_cargado(self):
        """Test del método contar_palabras usando texto cargado previamente"""
        texto = "hola mundo hola"
        self.contador.texto = texto
        
        resultado = self.contador.contar_palabras()
        
        self.assertEqual(resultado['hola'], 2)
        self.assertEqual(resultado['mundo'], 1)
    
    def test_obtener_estadisticas(self):
        """Test del método obtener_estadisticas"""
        texto = "python es genial python es genial"
        self.contador.contar_palabras(texto)
        
        estadisticas = self.contador.obtener_estadisticas()
        
        self.assertEqual(estadisticas['total_palabras'], 6)  # 6 palabras en total: "python es genial python es genial"
        self.assertEqual(estadisticas['palabras_unicas'], 3)  # 3 palabras únicas: python, es, genial
        self.assertEqual(estadisticas['palabra_mas_frecuente'], 'python')
        self.assertEqual(estadisticas['frecuencia_maxima'], 2)
    
    def test_obtener_estadisticas_sin_contador(self):
        """Test del método obtener_estadisticas sin contador inicializado"""
        estadisticas = self.contador.obtener_estadisticas()
        self.assertEqual(estadisticas, {})
    
    def test_metodo_analizar_archivo_completo(self):
        """Test del método analizar_archivo completo"""
        # Crear un archivo temporal para el test
        import tempfile
        import os
        
        texto_test = "python es genial python es genial"
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write(texto_test)
            archivo_temp = f.name
        
        try:
            # Test analizar archivo completo
            self.contador.analizar_archivo(archivo_temp)
            
            # Verificar que el contador se actualizó correctamente
            self.assertEqual(self.contador.contador['python'], 2)
            self.assertEqual(self.contador.contador['es'], 2)
            self.assertEqual(self.contador.contador['genial'], 2)
            
        finally:
            # Limpiar archivo temporal
            os.unlink(archivo_temp)


if __name__ == '__main__':
    # Ejecutar los tests
    unittest.main(verbosity=2)
