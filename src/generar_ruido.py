
import numpy as np
from pathlib import Path
from PIL import Image

from src.config import (
    SEMILLA,
    GAUSSIAN_SIGMA,
    SAL_PIMIENTA_PROBABILIDAD
)


def agregar_ruido_gaussiano(imagen, sigma, semilla=SEMILLA):
    """
    Agrega ruido gaussiano a una imagen en escala de grises.

    sigma controla la intensidad del ruido.
    """

    imagen = np.asarray(imagen, dtype=np.float32)

    rng = np.random.default_rng(semilla)

    ruido = rng.normal(
        loc=0,
        scale=sigma,
        size=imagen.shape
    )

    imagen_ruidosa = imagen + ruido

    imagen_ruidosa = np.clip(
        imagen_ruidosa,
        0,
        255
    )

    return imagen_ruidosa.astype(np.uint8)


def agregar_ruido_sal_pimienta(
    imagen,
    probabilidad,
    semilla=SEMILLA
):
    """
    Agrega ruido impulsivo (sal y pimienta).

    probabilidad representa la proporción total
    de píxeles que serán modificados.
    """

    imagen = np.asarray(imagen).copy()

    rng = np.random.default_rng(semilla)

    mascara = rng.random(imagen.shape)

    imagen[mascara < probabilidad / 2] = 0

    imagen[
        (mascara >= probabilidad / 2)
        & (mascara < probabilidad)
    ] = 255

    return imagen.astype(np.uint8)


def generar_variantes(
    imagen,
    identificador,
    directorio_salida
):
    """
    Genera todas las variantes de ruido configuradas.
    """

    directorio_salida = Path(directorio_salida)
    directorio_salida.mkdir(
        parents=True,
        exist_ok=True
    )

    resultados = []

    for sigma in GAUSSIAN_SIGMA:

        resultado = agregar_ruido_gaussiano(
            imagen,
            sigma
        )

        ruta = (
            directorio_salida
            / f"{identificador}_gauss_{sigma}.png"
        )

        Image.fromarray(resultado).save(ruta)

        resultados.append(ruta)

    for probabilidad in SAL_PIMIENTA_PROBABILIDAD:

        resultado = agregar_ruido_sal_pimienta(
            imagen,
            probabilidad
        )

        porcentaje = int(probabilidad * 100)

        ruta = (
            directorio_salida
            / f"{identificador}_sp_{porcentaje}.png"
        )

        Image.fromarray(resultado).save(ruta)

        resultados.append(ruta)

    return resultados


if __name__ == "__main__":

    print("Módulo de generación de ruido")
    print("Intensidades gaussianas:", GAUSSIAN_SIGMA)
    print(
        "Probabilidades sal y pimienta:",
        SAL_PIMIENTA_PROBABILIDAD
    )
    print("Funciones disponibles correctamente.")
