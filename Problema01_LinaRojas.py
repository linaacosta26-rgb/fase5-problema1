def clasificar_compromiso(duracion, clics):
    """Devuelve el nivel de compromiso de una sesión."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Cada fila contiene el ID, la duración en segundos y el número de clics.
sesiones = [
    ["C001", 181, 9],
    ["C002", 180, 9],
    ["C003", 59, 8],
    ["C004", 120, 2],
    ["C005", 60, 3],
    ["C006", 200, 8],
]

print("Informe de compromiso de las sesiones")
print("Cliente | Nivel de compromiso")

for cliente, duracion, clics in sesiones:
    nivel = clasificar_compromiso(duracion, clics)
    print(f"{cliente} | {nivel}")