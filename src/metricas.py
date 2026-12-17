
import time
import cv2
import numpy as np
from skimage.metrics import peak_signal_noise_ratio, structural_similarity


def calcular_psnr(original, procesada):
    """Calcula la relación señal-ruido en dB."""
    return float(
        peak_signal_noise_ratio(
            original,
            procesada,
            data_range=255
        )
    )


def calcular_ssim(original, procesada):
    """Calcula la similitud estructural."""
    return float(
        structural_similarity(
            original,
            procesada,
            data_range=255
        )
    )


def medir_tiempo(funcion, *args, **kwargs):
    """Ejecuta una función y mide su tiempo de procesamiento."""
    inicio = time.perf_counter()

    resultado = funcion(*args, **kwargs)

    fin = time.perf_counter()

    tiempo_ms = (fin - inicio) * 1000

    return resultado, tiempo_ms


def evaluar_imagen(original, procesada):
    """Calcula las métricas de calidad de una imagen."""
    return {
        "psnr": calcular_psnr(original, procesada),
        "ssim": calcular_ssim(original, procesada)
    }


if __name__ == "__main__":
    print("Módulo de métricas")
    print("Métricas disponibles:")
    print("- PSNR")
    print("- SSIM")
    print("- Tiempo de procesamiento")
    print("Funciones disponibles correctamente.")
