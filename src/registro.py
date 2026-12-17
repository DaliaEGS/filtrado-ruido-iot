
import csv
from pathlib import Path

ARCHIVO = (
    Path(__file__).resolve().parent.parent
    / "resultados"
    / "experimentos.csv"
)

COLUMNAS = [
    "imagen",
    "tipo_ruido",
    "intensidad_ruido",
    "filtro",
    "calidad_jpeg",
    "psnr_filtrado",
    "ssim_filtrado",
    "tiempo_filtro_ms",
    "psnr_jpeg",
    "ssim_jpeg",
    "tiempo_compresion_ms",
    "tamano_jpeg_bytes"
]


def inicializar_registro():
    """Crea el CSV con las columnas correctas."""

    ARCHIVO.parent.mkdir(parents=True, exist_ok=True)

    if ARCHIVO.exists():
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            primera_linea = archivo.readline().strip()

        encabezado = ",".join(COLUMNAS)

        if primera_linea != encabezado:
            ARCHIVO.unlink()

    if not ARCHIVO.exists():
        with open(
            ARCHIVO,
            "w",
            newline="",
            encoding="utf-8"
        ) as archivo:
            escritor = csv.DictWriter(
                archivo,
                fieldnames=COLUMNAS
            )
            escritor.writeheader()


def guardar_resultado(datos):
    """Guarda una evaluación en el archivo CSV."""

    inicializar_registro()

    with open(
        ARCHIVO,
        "a",
        newline="",
        encoding="utf-8"
    ) as archivo:
        escritor = csv.DictWriter(
            archivo,
            fieldnames=COLUMNAS
        )
        escritor.writerow(datos)
