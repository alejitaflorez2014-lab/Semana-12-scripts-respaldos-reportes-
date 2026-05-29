"""
Ejercicio 3 - Crear un reporte simple

Objetivo:
Crear una función que genere un archivo de texto con un resumen de producción.

Instrucciones:
1. Recibe el total y promedio de producción de leche.
2. Crea un texto con formato legible que incluya:
   - Un título: "REPORTE SIMPLE DE PRODUCCION"
   - Una línea separadora con signos igual
   - El total semanal de leche
   - El promedio diario de leche
   - Ambos valores con 2 decimales
3. Guarda el texto en la ruta especificada.

Formato esperado:
```
REPORTE SIMPLE DE PRODUCCION
============================
Total semanal de leche: 162.00
Promedio diario de leche: 23.14
```
"""

from pathlib import Path


def crear_reporte_simple(total_leche: float, promedio_leche: float, ruta_salida: str) -> None:
    """
    Crea un archivo de reporte simple con estadísticas de producción de leche.
    
    Args:
        total_leche: Total de litros de leche producidos en la semana
        promedio_leche: Promedio de litros de leche por día
        ruta_salida: Ruta donde se guardará el archivo de reporte
    
    Returns:
        None (crea el archivo como efecto secundario)
    
    Ejemplo:
        crear_reporte_simple(164, 23.42, "reporte_prueba.txt")
        # Crea un archivo llamado reporte_prueba.txt
    """
    texto = (
        "REPORTE SIMPLE DE PRODUCCION\n"
        "============================\n"
        f"Total semanal de leche: {total_leche:.2f}\n"
        f"Promedio diario de leche: {promedio_leche:.2f}\n"
    )
    Path(ruta_salida).write_text(texto, encoding="utf-8")


if __name__ == "__main__":
    # Prueba tu función aquí
    crear_reporte_simple(164, 23.42, "reporte_prueba.txt")
    print("Reporte simple creado.")
    
    # Verifica que el archivo existe
    if Path("reporte_prueba.txt").exists():
        print("Archivo creado exitosamente")
