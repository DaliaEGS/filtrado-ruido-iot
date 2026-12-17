
import numpy as np
from pathlib import Path
from PIL import Image

from src.config import (
    SEMILLA,
    ORIGINALES_DIR,
    RUIDOSAS_DIR,
    GAUSSIAN_SIGMA,
    SAL_PIMIENTA_PROBABILIDAD
)


def agregar_ruido_gaussiano(imagen, sigma, semilla):
    """Agrega ruido gaussiano a una imagen en escala de grises."""

    imagen = np.asarray(imagen, dtype=np.float32)
    rng = np.random.default_rng(semilla)

    ruido = rng.normal(
        loc=0,
        scale=sigma,
        size=imagen.shape
    )

    imagen_ruidosa = imagen + ruido

    return np.clip(imagen_ruidosa, 0, 255).astype(np.uint8)


def agregar_ruido_sal_pimienta(imagen, probabilidad, semilla):
    """Agrega ruido impulsivo de sal y pimienta."""

    imagen = np.asarray(imagen).copy()
    rng = np.random.default_rng(semilla)

    mascara = rng.random(imagen.shape)

    imagen[mascara < probabilidad / 2] = 0

    imagen[
        (mascara >= probabilidad / 2)
        & (mascara < probabilidad)
    ] = 255

    return imagen.astype(np.uint8)


def generar_variantes(imagen, identificador, directorio_salida):
    """Genera seis variantes de ruido por imagen."""

    directorio_salida = Path(directorio_salida)
    directorio_salida.mkdir(parents=True, exist_ok=True)

    resultados = []

    for sigma in GAUSSIAN_SIGMA:

        semilla = SEMILLA + identificador * 100 + sigma

        resultado = agregar_ruido_gaussiano(
            imagen,
            sigma,
            semilla
        )

        ruta = directorio_salida / f"chest_{identificador:03d}_gauss_{sigma}.png"
        Image.fromarray(resultado).save(ruta)

        resultados.append(ruta)

    for probabilidad in SAL_PIMIENTA_PROBABILIDAD:

        porcentaje = int(probabilidad * 100)
        semilla = SEMILLA + identificador * 100 + porcentaje + 1000

        resultado = agregar_ruido_sal_pimienta(
            imagen,
            probabilidad,
            semilla
        )

        ruta = directorio_salida / f"chest_{identificador:03d}_sp_{porcentaje}.png"
        Image.fromarray(resultado).save(ruta)

        resultados.append(ruta)

    return resultados


def procesar_dataset():
    """Genera ruido para todas las imágenes originales."""

    imagenes = sorted(ORIGINALES_DIR.glob("*.png"))

    if not imagenes:
        raise FileNotFoundError(
            f"No se encontraron imágenes en {ORIGINALES_DIR}"
        )

    print("Iniciando generación de ruido...")
    print("Imágenes originales:", len(imagenes))

    total_variantes = 0

    for indice, ruta in enumerate(imagenes):

        with Image.open(ruta) as imagen:
            imagen = imagen.convert("L")

            variantes = generar_variantes(
                imagen,
                indice,
                RUIDOSAS_DIR
            )

        total_variantes += len(variantes)

        if (indice + 1) % 10 == 0:
            print(
                f"Procesadas {indice + 1}/{len(imagenes)} "
                f"imágenes originales"
            )

    print("\nGeneración terminada.")
    print("Imágenes originales:", len(imagenes))
    print("Variantes generadas:", total_variantes)
    print("Directorio:", RUIDOSAS_DIR)

if __name__ == "__main__":

    print("Módulo de generación de ruido")
    print("Intensidades gaussianas:", GAUSSIAN_SIGMA)
    print(
        "Probabilidades sal y pimienta:",
        SAL_PIMIENTA_PROBABILIDAD
    )

    procesar_dataset()