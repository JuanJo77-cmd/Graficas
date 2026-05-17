import numpy as np
import matplotlib.pyplot as plt


# Datos aproximados de la grafica
errores = np.array([
    "ERROR08_2",
    "ERR011",
    "ERR007",
    "ERR005",
    "ERROR8_3",
    "ERR002",
    "ERR006",
    "ERR010",
    "ERR020",
    "ERR012",
    "ERROR8_1",
    "ERR008",
    "ERR001",
    "ERR004",
    "ERR012...",
    "ERR012...",
    "ERR013",
    "ERR018",
    "ERR019",
    "ERR012...",
    "ERR022",
    "ERR017",
    "ERR016",
    "ERR012...",
    "ERR012...",
    "ERR06_IT..."
])

reportes = np.array([
    2090, 1800, 1765, 1260, 1130, 820, 780, 265, 255, 240,
    225, 150, 135, 115, 100, 95, 85, 80, 10, 8, 6, 4, 3, 2, 1, 1
])

datos_csv = np.column_stack((errores, reportes))
np.savetxt(
    "reporte_errores_mintic.csv",
    datos_csv,
    delimiter=",",
    header="error,reportes",
    comments="",
    fmt="%s"
)

fig, ax = plt.subplots(figsize=(13, 5), facecolor="white")

ax.bar(errores, reportes, color="#3f51b5", width=0.85)

ax.set_ylim(0, 2100)
ax.set_yticks(np.arange(0, 2001, 500))
ax.set_yticklabels(["0", "500", "1.000", "1.500", "2.000"])

ax.grid(axis="y", color="#eeeeee")
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#999999")
ax.spines["bottom"].set_color("#999999")

ax.tick_params(axis="x", colors="#444444", labelsize=11, rotation=-90)
ax.tick_params(axis="y", colors="#444444", labelsize=12)

plt.tight_layout()
plt.savefig("grafica_reporte_errores_mintic.png", dpi=300, bbox_inches="tight")
plt.show()
