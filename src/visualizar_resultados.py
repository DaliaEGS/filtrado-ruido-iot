
import pandas as pd
import matplotlib.pyplot as plt

from src.config import RESULTADOS_DIR


ARCHIVO_CSV = RESULTADOS_DIR / "experimentos.csv"
DIRECTORIO_GRAFICAS = RESULTADOS_DIR / "graficas"


def cargar_resultados():
    """Carga los resultados experimentales."""

    if not ARCHIVO_CSV.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo: {ARCHIVO_CSV}"
        )

    datos = pd.read_csv(ARCHIVO_CSV)

    if datos.empty:
        raise ValueError("El archivo CSV no contiene resultados.")

    return datos


def graficar_psnr(datos):
    """Compara el PSNR por filtro y tipo de ruido."""

    resumen = datos.groupby(
        ["tipo_ruido", "filtro"]
    )["psnr_filtrado"].mean().reset_index()

    tabla = resumen.pivot(
        index="filtro",
        columns="tipo_ruido",
        values="psnr_filtrado"
    )

    tabla.plot(kind="bar", figsize=(10, 6))

    plt.title("Comparación de PSNR por filtro y tipo de ruido")
    plt.xlabel("Filtro")
    plt.ylabel("PSNR (dB)")
    plt.xticks(rotation=20)
    plt.legend(title="Tipo de ruido")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        DIRECTORIO_GRAFICAS / "psnr_por_filtro.png",
        dpi=300
    )
    plt.close()


def graficar_ssim(datos):
    """Compara el SSIM por filtro y tipo de ruido."""

    resumen = datos.groupby(
        ["tipo_ruido", "filtro"]
    )["ssim_filtrado"].mean().reset_index()

    tabla = resumen.pivot(
        index="filtro",
        columns="tipo_ruido",
        values="ssim_filtrado"
    )

    tabla.plot(kind="bar", figsize=(10, 6))

    plt.title("Comparación de SSIM por filtro y tipo de ruido")
    plt.xlabel("Filtro")
    plt.ylabel("SSIM")
    plt.xticks(rotation=20)
    plt.legend(title="Tipo de ruido")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        DIRECTORIO_GRAFICAS / "ssim_por_filtro.png",
        dpi=300
    )
    plt.close()


def graficar_tiempos(datos):
    """Compara los tiempos promedio de los filtros."""

    resumen = datos.groupby(
        ["tipo_ruido", "filtro"]
    )["tiempo_filtro_ms"].mean().reset_index()

    tabla = resumen.pivot(
        index="filtro",
        columns="tipo_ruido",
        values="tiempo_filtro_ms"
    )

    tabla.plot(kind="bar", figsize=(10, 6))

    plt.title("Tiempo promedio de ejecución por filtro")
    plt.xlabel("Filtro")
    plt.ylabel("Tiempo (ms)")
    plt.xticks(rotation=20)
    plt.legend(title="Tipo de ruido")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        DIRECTORIO_GRAFICAS / "tiempos_por_filtro.png",
        dpi=300
    )
    plt.close()


def graficar_compresion(datos):
    """Analiza calidad, tamaño y métricas JPEG."""

    resumen = datos.groupby(
        "calidad_jpeg"
    ).agg(
        psnr=("psnr_jpeg", "mean"),
        ssim=("ssim_jpeg", "mean"),
        tamano=("tamano_jpeg_bytes", "mean")
    ).reset_index()

    fig, ejes = plt.subplots(1, 2, figsize=(12, 5))

    ejes[0].plot(
        resumen["calidad_jpeg"],
        resumen["psnr"],
        marker="o",
        label="PSNR"
    )

    ejes[0].plot(
        resumen["calidad_jpeg"],
        resumen["ssim"],
        marker="s",
        label="SSIM"
    )

    ejes[0].set_title("Calidad JPEG y métricas")
    ejes[0].set_xlabel("Calidad JPEG")
    ejes[0].set_ylabel("Valor de la métrica")
    ejes[0].legend()
    ejes[0].grid(alpha=0.3)

    ejes[1].plot(
        resumen["calidad_jpeg"],
        resumen["tamano"] / 1024,
        marker="o"
    )

    ejes[1].set_title("Tamaño promedio de archivo JPEG")
    ejes[1].set_xlabel("Calidad JPEG")
    ejes[1].set_ylabel("Tamaño (KB)")
    ejes[1].grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        DIRECTORIO_GRAFICAS / "analisis_compresion.png",
        dpi=300
    )
    plt.close()


def graficar_psnr_intensidad(datos):
    """Muestra el PSNR según la intensidad de cada tipo de ruido."""

    configuraciones = [
        ("gauss", "Ruido gaussiano", "σ"),
        ("sp", "Ruido sal y pimienta", "Probabilidad (%)")
    ]

    for tipo_ruido, nombre, etiqueta in configuraciones:

        subconjunto = datos[
            datos["tipo_ruido"] == tipo_ruido
        ]

        resumen = subconjunto.groupby(
            ["intensidad_ruido", "filtro"]
        )["psnr_filtrado"].mean().reset_index()

        tabla = resumen.pivot(
            index="intensidad_ruido",
            columns="filtro",
            values="psnr_filtrado"
        )

        tabla.plot(
            marker="o",
            figsize=(10, 6)
        )

        plt.title(f"PSNR según intensidad - {nombre}")
        plt.xlabel(f"Intensidad del ruido ({etiqueta})")
        plt.ylabel("PSNR (dB)")
        plt.legend(title="Filtro")
        plt.grid(alpha=0.3)
        plt.tight_layout()

        plt.savefig(
            DIRECTORIO_GRAFICAS /
            f"psnr_intensidad_{tipo_ruido}.png",
            dpi=300
        )

        plt.close()


def graficar_ssim_intensidad(datos):
    """Muestra el SSIM según la intensidad de cada tipo de ruido."""

    configuraciones = [
        ("gauss", "Ruido gaussiano", "σ"),
        ("sp", "Ruido sal y pimienta", "Probabilidad (%)")
    ]

    for tipo_ruido, nombre, etiqueta in configuraciones:

        subconjunto = datos[
            datos["tipo_ruido"] == tipo_ruido
        ]

        resumen = subconjunto.groupby(
            ["intensidad_ruido", "filtro"]
        )["ssim_filtrado"].mean().reset_index()

        tabla = resumen.pivot(
            index="intensidad_ruido",
            columns="filtro",
            values="ssim_filtrado"
        )

        tabla.plot(
            marker="o",
            figsize=(10, 6)
        )

        plt.title(f"SSIM según intensidad - {nombre}")
        plt.xlabel(f"Intensidad del ruido ({etiqueta})")
        plt.ylabel("SSIM")
        plt.legend(title="Filtro")
        plt.grid(alpha=0.3)
        plt.tight_layout()

        plt.savefig(
            DIRECTORIO_GRAFICAS /
            f"ssim_intensidad_{tipo_ruido}.png",
            dpi=300
        )

        plt.close()


def generar_graficas():
    """Genera todas las gráficas experimentales."""

    DIRECTORIO_GRAFICAS.mkdir(
        parents=True,
        exist_ok=True
    )

    datos = cargar_resultados()

    print("Resultados cargados:", len(datos))

    graficar_psnr(datos)
    print("Gráfica PSNR generada.")

    graficar_ssim(datos)
    print("Gráfica SSIM generada.")

    graficar_tiempos(datos)
    print("Gráfica de tiempos generada.")

    graficar_compresion(datos)
    print("Gráfica de compresión generada.")

    graficar_psnr_intensidad(datos)
    print("Gráficas PSNR por intensidad generadas.")

    graficar_ssim_intensidad(datos)
    print("Gráficas SSIM por intensidad generadas.")

    print("\nTodas las gráficas fueron generadas.")
    print("Directorio:", DIRECTORIO_GRAFICAS)


if __name__ == "__main__":
    generar_graficas()
