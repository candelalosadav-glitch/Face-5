# Problema 4 - Conteo de títulos que cumplen dos criterios

# Matriz: [título, año, calificación, género]
catalogo = [
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Parasite", 2019, 8.5, "Suspenso"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Cars 2", 2011, 6.1, "Animación"],
    ["The Room", 2003, 3.7, "Drama"],
    ["Interstellar", 2014, 8.7, "Ciencia ficción"],
    ["Avatar", 2009, 7.9, "Aventura"],
]

# Criterios definidos por mí
CALIFICACION_MINIMA = 8.0
ANIO_LIMITE = 2015  # cuenta los títulos estrenados desde este año en adelante


def contar_titulos(matriz, calificacion_minima, anio_limite):
    """Cuenta los títulos con calificación >= mínima Y año >= límite."""
    total = 0
    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]
        if calificacion >= calificacion_minima and anio >= anio_limite:
            total += 1
    return total


resultado = contar_titulos(catalogo, CALIFICACION_MINIMA, ANIO_LIMITE)
print(f"Títulos con calificación >= {CALIFICACION_MINIMA} y estrenados desde {ANIO_LIMITE}: {resultado}")
