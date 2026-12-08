"""
charfun.py
Módulo que contiene la lógica para determinar si una cadena proporcionada
es palíndroma, ignorando espacios, signos de puntuación, mayúsculas, tildes
y diéresis.

Última Modificación: 08/12/2026
Autor: Zamira Grippi
Dependencias: unicodedata
"""

import unicodedata


def quitar_tildes(texto):
    """
    Elimina tildes y diéresis de las vocales mediante normalización Unicode NFD,
    conservando intacta la letra 'ñ' / 'Ñ'.
    """
    resultado = []
    # Descomponemos caracteres acentuados en carácter base + marca diacrítica
    texto_nfd = unicodedata.normalize("NFD", texto)

    for i, caracter in enumerate(texto_nfd):
        # Si es una tilde de la ñ (\u0303) precedida de 'n' o 'N', la conservamos
        if caracter == "\u0303" and i > 0 and texto_nfd[i - 1] in ("n", "N"):
            resultado.append(caracter)
        # Descartamos el resto de marcas diacríticas (tildes agudas, diéresis, etc.)
        elif unicodedata.category(caracter) != "Mn":
            resultado.append(caracter)

    return unicodedata.normalize("NFC", "".join(resultado))


def esPalindromo(cadena):
    """
    Función que verifica si una cadena es palíndroma.
    Ignora espacios, signos de puntuación, mayúsculas, tildes y diéresis.
    Devuelve False si la entrada no es un str o no contiene caracteres válidos.
    """
    # Protección frente a mal uso: si no es una cadena de texto, devolvemos False
    if not isinstance(cadena, str):
        return False

    # Normalizamos tildes/diéresis y pasamos a minúsculas
    cadena_sin_tildes = quitar_tildes(cadena).lower()

    # Conservamos únicamente caracteres alfanuméricos (letras y números)
    cadena_limpia = "".join(
        char for char in cadena_sin_tildes if char.isalnum()
    )

    # Si tras limpiar no queda ningún carácter (cadena vacía o solo símbolos), no es palíndromo
    if not cadena_limpia:
        return False

    # Comparamos la cadena limpia con su versión invertida
    return cadena_limpia == cadena_limpia[::-1]


def ejecutar_consola():
    """
    Bucle interactivo que solicita frases al usuario hasta que escribe 'salir'.
    """
    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")

        if frase.strip().lower() == "salir":
            print("Programa finalizado.")
            break

        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


if __name__ == "__main__":
    ejecutar_consola()