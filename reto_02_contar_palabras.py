def contar_palabras(frase: str | None) -> int:
    """
    Cuenta palabras en una frase de forma segura.

    Reglas:
    - None -> 0
    - No str -> TypeError
    - str -> número de palabras separadas por espacios (ignorando espacios extra)
    """
    if frase is None:
        return 0

    if not isinstance(frase, str):
        raise TypeError("El parámetro 'frase' debe ser una cadena (str) o None.")

    palabras = frase.split()
    return len(palabras)
