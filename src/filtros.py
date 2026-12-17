
import cv2
import numpy as np

from src.config import TAMANO_KERNEL


def filtro_media(imagen, kernel=TAMANO_KERNEL):
    """Aplica un filtro de promedio."""
    return cv2.blur(imagen, (kernel, kernel))


def filtro_gaussiano_2d(imagen, kernel=TAMANO_KERNEL):
    """Aplica un filtro gaussiano bidimensional."""
    return cv2.GaussianBlur(
        imagen,
        (kernel, kernel),
        sigmaX=0
    )


def filtro_gaussiano_separable(imagen, kernel=TAMANO_KERNEL):
    """Aplica el filtro gaussiano mediante dos pasadas separables."""
    gaussiano_horizontal = cv2.getGaussianKernel(kernel, 0)

    gaussiano_vertical = gaussiano_horizontal.T

    resultado = cv2.sepFilter2D(
        imagen,
        ddepth=-1,
        kernelX=gaussiano_horizontal,
        kernelY=gaussiano_vertical
    )

    return resultado


def filtro_mediana(imagen, kernel=TAMANO_KERNEL):
    """Aplica un filtro de mediana."""
    return cv2.medianBlur(imagen, kernel)


def aplicar_filtros(imagen):
    """Aplica todos los filtros disponibles a una imagen."""
    return {
        "media": filtro_media(imagen),
        "gaussiano_2d": filtro_gaussiano_2d(imagen),
        "gaussiano_separable": filtro_gaussiano_separable(imagen),
        "mediana": filtro_mediana(imagen)
    }


if __name__ == "__main__":
    print("Módulo de filtros")
    print("Filtros disponibles:")
    print("- Media")
    print("- Gaussiano 2D")
    print("- Gaussiano separable")
    print("- Mediana")
    print("Kernel:", TAMANO_KERNEL)
