
from pathlib import Path

# ==========================================
# RUTAS DEL PROYECTO
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
ORIGINALES_DIR = DATA_DIR / "originales"
RUIDOSAS_DIR = DATA_DIR / "ruidosas"
FILTRADAS_DIR = DATA_DIR / "filtradas"

RESULTADOS_DIR = BASE_DIR / "resultados"

# ==========================================
# CONFIGURACIÓN DE IMÁGENES
# ==========================================

RESOLUCION = (224, 224)
CANTIDAD_IMAGENES = 100
FORMATO_IMAGEN = ".png"

# ==========================================
# CONFIGURACIÓN DEL RUIDO
# ==========================================

SEMILLA = 42

# Ruido gaussiano
GAUSSIAN_SIGMA = [10, 20, 30]

# Ruido impulsivo
SAL_PIMIENTA_PROBABILIDAD = [0.01, 0.03, 0.05]

# ==========================================
# CONFIGURACIÓN DE FILTROS
# ==========================================

TAMANO_KERNEL = 3

FILTROS = [
    "media",
    "gaussiano_2d",
    "gaussiano_separable",
    "mediana"
]

# ==========================================
# COMPRESIÓN JPEG
# ==========================================

JPEG_QUALITIES = [95, 75, 50]

# ==========================================
# MÉTRICAS
# ==========================================

METRICAS = [
    "PSNR",
    "SSIM",
    "TIEMPO",
    "TAMANO_JPEG"
]

# ==========================================
# CREAR DIRECTORIOS
# ==========================================

for directorio in [
    ORIGINALES_DIR,
    RUIDOSAS_DIR,
    FILTRADAS_DIR,
    RESULTADOS_DIR
]:
    directorio.mkdir(parents=True, exist_ok=True)

print("Configuración experimental cargada.")