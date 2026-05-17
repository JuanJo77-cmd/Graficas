import numpy as np
import matplotlib.pyplot as plt


# Datos aproximados de la grafica
zonas = np.array([
    "PLAZA DE LA ADUANA",
    "BIBLIOTECA DISTRITAL BAYUNCA",
    "INSPECCION DE POLICIA CIUDADELA 2000",
    "CIUDADELA LA PAZ",
    "PATINODROMO EL CAMPESTRE",
    "INSPECCION NUEVO PARAISO",
    "INSPECCION DE POLICIA ARROYO GRANDE",
    "INSPECCION DE POLICIA SANTA ANA",
    "CENTRO DE VIDA PONTEZUELA",
    "PARQUE BRUSELAS",
    "INSPECCION DE POLICIA DE BOCAGRANDE",
    "PARQUE SAN FRANCISCO",
    "INSPECCION DE POLICIA DE TERNERA",
    "INSPECCION DE POLICIA EL POZON",
    "IE FREDONIA",
    "INSPECCION DE POLICIA BARU",
    "INSPECCION DE POLICIA DE LAS PALMERAS",
    "PARQUE_ROMAN",
    "BIBLIOTECA BICENTENARIO",
    "PORTAL DE LOS DULCES",
    "BIBLIOTECA PONTEZUELA",
    "INSPECCION DE POLICIA BLAS DE LEZO",
    "PARQUE DANIEL LEMAITRE",
    "BIBLIOTECA BOQUILLA",
    "PARQUE ESPIRITU DEL MANGLAR",
    "POLIDEPORTIVO_CALAMARES",
    "INSPECCION DE POLICIA BOSQUE",
    "INSPECCION DE POLICIA ARROYO DE PIEDRA",
    "IE JORGE ARTEL",
    "PARQUE SAN FERNANDO LA FLORIDA",
    "BIBLIOTECA COLOMBIATON",
    "BIBLIOTECA_CHILE",
    "BIBLIOTECA PUNTA CANOA",
    "IE TIERRA BAJA",
    "IE ACISCLO DE AVILA TORRES"
])

dispositivos = np.array([
    11250, 5700, 4850, 4700, 3900, 3300, 3200, 3000, 2850,
    2700, 2650, 2620, 2550, 2500, 2400, 2350, 2200, 2050,
    1950, 1870, 1800, 1720, 1650, 1600, 1450, 1350, 1280,
    1180, 1120, 1040, 800, 520, 450, 260, 40
])

datos_csv = np.column_stack((zonas, dispositivos))
np.savetxt(
    "dispositivos_conectados_zonas_wifi_cartagena.csv",
    datos_csv,
    delimiter=",",
    header="zona,dispositivos_conectados",
    comments="",
    fmt="%s"
)

fig, ax = plt.subplots(figsize=(13, 5), facecolor="white")

ax.bar(zonas, dispositivos, color="#3f51b5", width=0.85)

ax.set_ylim(0, 11250)
ax.set_yticks(np.arange(0, 10001, 2000))
ax.set_yticklabels(["0", "2.000", "4.000", "6.000", "8.000", "10K"])

ax.grid(axis="y", color="#eeeeee")
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#999999")
ax.spines["bottom"].set_color("#999999")

ax.tick_params(axis="x", colors="#444444", labelsize=11, rotation=-90)
ax.tick_params(axis="y", colors="#444444", labelsize=12)

plt.tight_layout()
plt.savefig("grafica_dispositivos_conectados_zonas_wifi_cartagena.png", dpi=300, bbox_inches="tight")
plt.show()
