
from pathlib import Path
import numpy as np
from PIL import Image

from src.config import (
    ORIGINALES_DIR,
    RUIDOSAS_DIR,
    FILTRADAS_DIR,
    FILTROS,
    JPEG_QUALITIES
)

from src.filtros import (
    filtro_media,
    filtro_gaussiano_2d,
    filtro_gaussiano_separable,
    filtro_mediana
)

from src.compresion import comprimir_jpeg
from src.metricas import medir_tiempo, evaluar_imagen
from src.registro import guardar_resultado, inicializar_registro


FUNCIONES_FILTRO = {
    "media": filtro_media,
    "gaussiano_2d": filtro_gaussiano_2d,
    "gaussiano_separable": filtro_gaussiano_separable,
    "mediana": filtro_mediana
}


def obtener_datos_archivo(ruta):
    """Extrae identificador, tipo e intensidad del nombre."""

    partes = Path(ruta).stem.split("_")

    identificador = "_".join(partes[:2])
    tipo_ruido = partes[2]
    intensidad = int(partes[3])

    return identificador, tipo_ruido, intensidad


def cargar_imagen(ruta):
    """Carga una imagen en escala de grises."""

    with Image.open(ruta) as imagen:
        return np.asarray(imagen.convert("L"), dtype=np.uint8)


def ejecutar_experimento(limite_imagenes=None):
    """Ejecuta los experimentos de filtrado y compresión."""

    inicializar_registro()

    imagenes_ruidosas = sorted(RUIDOSAS_DIR.glob("*.png"))

    if limite_imagenes is not None:
        imagenes_ruidosas = imagenes_ruidosas[:limite_imagenes]

    if not imagenes_ruidosas:
        raise FileNotFoundError(
            f"No se encontraron imágenes en {RUIDOSAS_DIR}"
        )

    FILTRADAS_DIR.mkdir(parents=True, exist_ok=True)

    total = 0

    print("\nIniciando experimentos...")
    print("Imágenes ruidosas:", len(imagenes_ruidosas))
    print("Filtros:", len(FILTROS))
    print("Calidades JPEG:", JPEG_QUALITIES)

    for indice, ruta_ruidosa in enumerate(imagenes_ruidosas, start=1):

        identificador, tipo_ruido, intensidad = (
            obtener_datos_archivo(ruta_ruidosa)
        )

        ruta_original = ORIGINALES_DIR / f"{identificador}.png"

        if not ruta_original.exists():
            print("No se encontró la imagen original:", identificador)
            continue

        original = cargar_imagen(ruta_original)
        ruidosa = cargar_imagen(ruta_ruidosa)

        for nombre_filtro in FILTROS:

            if nombre_filtro not in FUNCIONES_FILTRO:
                raise ValueError(
                    f"Filtro no reconocido: {nombre_filtro}"
                )

            funcion = FUNCIONES_FILTRO[nombre_filtro]

            # Medición independiente del tiempo de filtrado.
            filtrada, tiempo_filtro = medir_tiempo(
                funcion,
                ruidosa
            )

            metricas_filtrado = evaluar_imagen(
                original,
                filtrada
            )

            # Guardar imagen filtrada sin compresión JPEG.
            carpeta_filtro = FILTRADAS_DIR / nombre_filtro
            carpeta_filtro.mkdir(parents=True, exist_ok=True)

            nombre_filtrado = (
                f"{Path(ruta_ruidosa).stem}_{nombre_filtro}.png"
            )

            Image.fromarray(filtrada).save(
                carpeta_filtro / nombre_filtrado
            )

            for calidad in JPEG_QUALITIES:

                # Medición independiente del tiempo de compresión.
                resultado_jpeg, tiempo_compresion = medir_tiempo(
                    comprimir_jpeg,
                    filtrada,
                    calidad
                )

                imagen_jpeg, tamano_jpeg = resultado_jpeg

                metricas_jpeg = evaluar_imagen(
                    original,
                    imagen_jpeg
                )

                datos = {
                    "imagen": identificador,
                    "tipo_ruido": tipo_ruido,
                    "intensidad_ruido": intensidad,
                    "filtro": nombre_filtro,
                    "calidad_jpeg": calidad,
                    "psnr_filtrado": metricas_filtrado["psnr"],
                    "ssim_filtrado": metricas_filtrado["ssim"],
                    "tiempo_filtro_ms": tiempo_filtro,
                    "psnr_jpeg": metricas_jpeg["psnr"],
                    "ssim_jpeg": metricas_jpeg["ssim"],
                    "tiempo_compresion_ms": tiempo_compresion,
                    "tamano_jpeg_bytes": tamano_jpeg
                }

                guardar_resultado(datos)
                total += 1

        if indice % 20 == 0:
            print(
                f"Imágenes procesadas: "
                f"{indice}/{len(imagenes_ruidosas)}"
            )

    print("\nExperimentos terminados.")
    print("Evaluaciones registradas:", total)
    print("Archivo de resultados: resultados/experimentos.csv")


if __name__ == "__main__":
    ejecutar_experimento()
