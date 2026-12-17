
import cv2
import numpy as np


def comprimir_jpeg(imagen, calidad=95):
    """
    Comprime una imagen en formato JPEG.

    Retorna:
        imagen_decodificada: imagen después de comprimir y descomprimir.
        tamano_bytes: tamaño del archivo JPEG en bytes.
    """
    parametros = [
        cv2.IMWRITE_JPEG_QUALITY,
        int(calidad)
    ]

    correcto, buffer = cv2.imencode(
        ".jpg",
        imagen,
        parametros
    )

    if not correcto:
        raise RuntimeError("No fue posible codificar la imagen JPEG.")

    tamano_bytes = len(buffer)

    imagen_decodificada = cv2.imdecode(
        buffer,
        cv2.IMREAD_GRAYSCALE
    )

    if imagen_decodificada is None:
        raise RuntimeError("No fue posible decodificar la imagen JPEG.")

    return imagen_decodificada, tamano_bytes


if __name__ == "__main__":
    print("Módulo de compresión JPEG")
    print("Calidades configurables: 95, 75 y 50")
    print("Funciones disponibles correctamente.")
