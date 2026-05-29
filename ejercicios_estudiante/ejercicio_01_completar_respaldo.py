"""
Ejercicio 1 - Completar nombre de respaldo

Objetivo:
Crear una funcion que genere un nombre de respaldo con fecha y hora.

Instruccion:
Completa la funcion generar_nombre_respaldo. 
El resultado debe ser similar a: respaldo_produccion_finca_2026-05-27_143000.csv

PASOS:
1. Importa lo que necesites de datetime y pathlib.
2. Crea un objeto Path a partir del nombre del archivo.
3. Extrae el nombre base del archivo y su extension.
4. Obtén la marca de tiempo actual en formato AAAA-MM-DD_HHMMSS.
5. Construye y retorna el nombre completo del respaldo.
"""

from datetime import datetime
from pathlib import Path


def generar_nombre_respaldo(nombre_archivo_original: str) -> str:
    """
    Recibe el nombre de un archivo y retorna un nombre de respaldo con timestamp.
    
    Ejemplo:
        Input: "produccion_finca.csv"
        Output: "respaldo_produccion_finca_2026-05-27_143000.csv"
    """
    ruta_original = Path(nombre_archivo_original)
    marca_tiempo = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    return f"respaldo_{ruta_original.stem}_{marca_tiempo}{ruta_original.suffix}"


if __name__ == "__main__":
    # Prueba tu función aquí
    resultado = generar_nombre_respaldo("produccion_finca.csv")
    print(resultado)
    # Resultado esperado similar a: respaldo_produccion_finca_2026-05-28_081234.csv
