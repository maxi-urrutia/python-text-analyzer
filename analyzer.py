def analizar_texto(texto):
    """
    Analyzes a text and returns word statistics.
    """

    texto = texto.lower()

    # Remove punctuation
    for signo in ["!", "?", ",", ".", ":", ";"]:
        texto = texto.replace(signo, "")

    palabras = texto.split()

    frecuencias = {}
    for palabra in palabras:
        if palabra.isalpha():
            if palabra in frecuencias:
                frecuencias[palabra] += 1
            else:
                frecuencias[palabra] = 1

    total_palabras = 0
    for cantidad in frecuencias.values():
        total_palabras += cantidad

    palabras_unicas = len(frecuencias)

    mas_frecuente = None
    mayor = None
    for palabra, cantidad in frecuencias.items():
        if mayor is None or cantidad > mayor:
            mayor = cantidad
            mas_frecuente = palabra

    return {
        "total_palabras": total_palabras,
        "palabras_unicas": palabras_unicas,
        "mas_frecuente": mas_frecuente,
        "frecuencias": frecuencias
    }
