import sys
import ctypes
import requests

def verificar_clima():
    # 1. Definir el endpoint de la API
    url = "https://wttr.in/Santiago?format=j1"
    
    try:
        # 2. Hacer la petición HTTP con un tiempo de espera (timeout) de 5 segundos
        respuesta = requests.get(url, timeout=5)
        respuesta.raise_for_status()  # Verifica si hubo errores en el servidor
        
        # 3. Procesar los datos JSON
        datos = respuesta.json()
        temp_actual = datos['current_condition'][0]['temp_C']
        descripcion = datos['current_condition'][0]['weatherDesc'][0]['value'].lower()
        
        # 4. Evaluar la condición de lluvia
        # 'rain' en inglés cubre palabras como rain, rainy, heavy rain, etc.
        if "rain" in descripcion or "shower" in descripcion:
            ctypes.windll.user32.MessageBoxW(
                0, 
                f"¡Alerta de lluvia hoy en Santiago!\nTemperatura actual: {temp_actual}°C\nCondición: {descripcion}", 
                "Alerta Meteorológica", 
                0x30  # Icono de advertencia amarillo
            )
        else:
            ctypes.windll.user32.MessageBoxW(
                0, 
                f"No se detecta lluvia. El cielo está: {descripcion}.\nTemperatura actual: {temp_actual}°C", 
                "Reporte del Clima", 
                0x40  # Icono de información azul
            )
            
    except requests.exceptions.ConnectionError:
        # 5. Manejo del error de conexión solicitado
        ctypes.windll.user32.MessageBoxW(
            0, 
            "No se pudo establecer la conexión a internet.\nPor favor, verifica tu red e intenta de nuevo.", 
            "Error de Conexión", 
            0x10  # Icono de error crítico rojo
        )
    except Exception as e:
        # Atrapa cualquier otro error inesperado
        ctypes.windll.user32.MessageBoxW(
            0, 
            f"Ocurrió un error inesperado: {e}", 
            "Error", 
            0x10
        )

if __name__ == "__main__":
    verificar_clima()