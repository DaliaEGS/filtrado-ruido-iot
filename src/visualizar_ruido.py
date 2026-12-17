import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from src.config import ORIGINALES_DIR, RUIDOSAS_DIR

identificador = 0

archivos = [
    ORIGINALES_DIR / f"chest_{identificador:03d}.png",
    RUIDOSAS_DIR / f"chest_{identificador:03d}_gauss_10.png",
    RUIDOSAS_DIR / f"chest_{identificador:03d}_gauss_20.png",
    RUIDOSAS_DIR / f"chest_{identificador:03d}_gauss_30.png",
    RUIDOSAS_DIR / f"chest_{identificador:03d}_sp_1.png",
    RUIDOSAS_DIR / f"chest_{identificador:03d}_sp_3.png",
    RUIDOSAS_DIR / f"chest_{identificador:03d}_sp_5.png"
]

titulos = [
    "Original",
    "Gaussiano sigma 10",
    "Gaussiano sigma 20",
    "Gaussiano sigma 30",
    "Sal y pimienta 1%",
    "Sal y pimienta 3%",
    "Sal y pimienta 5%"
]

fig, ejes = plt.subplots(2, 4, figsize=(14, 7))

for eje, archivo, titulo in zip(ejes.flat, archivos, titulos):

    with Image.open(archivo) as imagen:
        datos = np.asarray(imagen.convert("L"))

    eje.imshow(datos, cmap="gray", vmin=0, vmax=255)
    eje.set_title(titulo)
    eje.axis("off")

ejes.flat[-1].axis("off")

plt.suptitle("Comparación de imágenes originales y con ruido")
plt.tight_layout()
plt.show()
