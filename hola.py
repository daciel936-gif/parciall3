equipos = {
    "Portugal": 0,
    "Congo Democrático": 0,
    "Uzbekistán": 0,
    "Colombia": 0
}
partidos = [
    ("Colombia", 3, "Uzbekistán", 0),
    ("Portugal", 3, "Congo Democrático", 0),
    ("Colombia", 1, "Portugal", 1),
    ("Uzbekistán", 2, "Congo Democrático", 2),
    ("Colombia", 2, "Congo Democrático", 0),
    ("Portugal", 2, "Uzbekistán", 0)
]
for partido in partidos:

    equipo1 = partido[0]
    goles1 = partido[1]
    equipo2 = partido[2]
    goles2 = partido[3]

    if goles1 > goles2:
        equipos[equipo1] += 3

    elif goles2 > goles1:
        equipos[equipo2] += 3

    else:
        equipos[equipo1] += 1
        equipos[equipo2] += 1
nombres = list(equipos.keys())

for i in range(len(nombres)):

    for j in range(i + 1, len(nombres)):

        equipo_actual = nombres[i]
        siguiente_equipo = nombres[j]

        puntos_actual = equipos[equipo_actual]
        puntos_siguiente = equipos[siguiente_equipo]

        if puntos_siguiente > puntos_actual:

            temporal = nombres[i]
            nombres[i] = nombres[j]
            nombres[j] = temporal

print("Tabla de posiciones\n")
for i in range(len(nombres)):

    nombre = nombres[i]
    puntos = equipos[nombre]

    print(i + 1, "-", nombre, "-", puntos, "puntos")