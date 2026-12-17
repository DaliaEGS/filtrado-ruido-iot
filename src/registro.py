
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
    "psnr",
    "ssim",
    "tiempo_ms",
    "tamano_jpeg_bytes"
]

def inicializar_registro():

    ARCHIVO.parent.mkdir(
        parents=True,
        exist_ok=True
    )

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