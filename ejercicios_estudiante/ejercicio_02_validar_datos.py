"""
Ejercicio 2 - Validar datos de producción

Objetivo:
Crear una función que valide si una cantidad es correcta.

Reglas de validación:
1. La cantidad NO puede estar vacía.
2. La cantidad DEBE ser numérica (puede ser decimal).
3. La cantidad NO puede ser negativa.

Instrucciones:
1. Recibe un valor como texto.
2. Limpia espacios en blanco.
3. Verifica que no esté vacío.
4. Intenta convertir a número flotante.
5. Valida que no sea negativo.
6. Retorna True si todo es válido, False si hay algún error.
"""


def validar_cantidad(valor: str) -> bool:
    """
    Valida si una cantidad es correcta.
    
    Args:
        valor: Texto que contiene la cantidad a validar
        
    Returns:
        True si la cantidad es válida, False en caso contrario
    
    Ejemplos:
        validar_cantidad("20")      # True
        validar_cantidad("13.5")    # True
        validar_cantidad("0")       # True
        validar_cantidad("-5")      # False (negativo no permitido)
        validar_cantidad("")        # False (vacío)
        validar_cantidad("abc")     # False (no numérico)
    """
    valor = (valor or "").strip()
    if not valor:
        return False

    try:
        cantidad = float(valor)
    except ValueError:
        return False

    return cantidad >= 0


if __name__ == "__main__":
    # Pruebas para verificar tu implementación
    pruebas = ["20", "0", "-5", "", "abc", "13.5"]
    for prueba in pruebas:
        resultado = validar_cantidad(prueba)
        print(f"validar_cantidad('{prueba}') => {resultado}")
