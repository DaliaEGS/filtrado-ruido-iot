
from pathlib import Path
import medmnist
from medmnist import ChestMNIST
from PIL import Image
import numpy as np

# ==========================================
# CONFIGURACIÓN
# ==========================================

ROOT = Path(__file__).resolve().parent.parent / "data" / "originales"

ROOT.mkdir(parents=True, exist_ok=True)

CANTIDAD_IMAGENES = 100
RESOLUCION = 224

# ==========================================
# DESCARGA DEL DATASET
# ==========================================

print("Cargando ChestMNIST...")

dataset = ChestMNIST(
    split="train",
    root=str(ROOT),
    download=True,
    size=RESOLUCION
)

print("Dataset descargado correctamente.")
print("Versión MedMNIST:", medmnist.__version__)
print("Total de imágenes disponibles:", len(dataset))

# ==========================================
# SELECCIÓN Y GUARDADO
# ==========================================

cantidad = min(CANTIDAD_IMAGENES, len(dataset))

for i in range(cantidad):

    imagen, etiqueta = dataset[i]

    # Convertir a escala de grises
    imagen = imagen.convert("L")

    # Guardar imagen
    ruta = ROOT / f"chest_{i:03d}.png"

    imagen.save(ruta)

    if (i + 1) % 20 == 0:
        print(f"Guardadas {i + 1} imágenes")

print("\nDescarga y selección terminadas.")
print(f"Imágenes guardadas: {cantidad}")
print(f"Resolución: {RESOLUCION} x {RESOLUCION}")
print(f"Directorio: {ROOT}")
