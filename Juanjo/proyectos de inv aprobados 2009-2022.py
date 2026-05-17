import numpy as np
import matplotlib.pyplot as plt


# Datos aproximados de la grafica
anios = np.arange(2007, 2023)
proyectos = np.array([
    1, 90, 272, 640, 96, 560, 92, 335,
    255, 147, 172, 225, 176, 38, 58, 0
])

datos_csv = np.column_stack((anios, proyectos))
np.savetxt(
    "proyectos_de_inv_aprobados_2009_2022.csv",
    datos_csv,
    delimiter=",",
    header="anio,proyectos_aprobados",
    comments="",
    fmt="%d"
)

fig, ax = plt.subplots(figsize=(13, 5), facecolor="white")

ax.bar(anios, proyectos, color="#3f51b5", width=0.98, edgecolor="white", linewidth=0.5)

ax.set_xlim(2006, 2022)
ax.set_ylim(0, 650)

ax.set_xticks(np.arange(2006, 2023, 2))
ax.set_xticklabels([f"{anio:.3f}" for anio in np.arange(2006, 2023, 2)])
ax.set_yticks(np.arange(0, 601, 100))

ax.grid(axis="y", color="#eeeeee")
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#aaaaaa")
ax.spines["bottom"].set_color("#aaaaaa")

ax.tick_params(axis="x", colors="#444444", labelsize=12)
ax.tick_params(axis="y", colors="#444444", labelsize=12)

plt.tight_layout()
plt.show()
