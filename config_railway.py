# Configuración específica para Railway (producción)
# Este archivo SÍ se puede subir al repositorio porque no contiene rutas privadas

import os
from pathlib import Path

# Detectar si estamos en Railway
IS_PRODUCTION = os.environ.get('RAILWAY_ENVIRONMENT') is not None

# Configuración para Railway (producción)
BASE_DIR = Path(__file__).parent
LOGO_PATH = BASE_DIR / "static" / "Creditu.png"
DATOS_PATH = BASE_DIR / "data" / "MHE Post FirmaV 93.xlsx"
PLANTILLA_PATH = BASE_DIR / "data" / "Certificados Prepagos & Portabilidad mutuo habitacional.xlsm"
UF_PATH = BASE_DIR / "data" / "Valor UF.xlsx"
SALIDA_DIR = BASE_DIR / "temp_certificates"

# Configuración adicional
TEMP_DIR = BASE_DIR / "temp"
