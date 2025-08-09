# Archivo de configuración de ejemplo
# Copia este archivo como config.py y ajusta las rutas según tu configuración

import os
from pathlib import Path

# Configuración de rutas para desarrollo local
# IMPORTANTE: Ajusta estas rutas según tu configuración personal
# NO subas este archivo con tus rutas reales al repositorio

# Detectar si estamos en Railway o en desarrollo local
IS_PRODUCTION = os.environ.get('RAILWAY_ENVIRONMENT') is not None

if IS_PRODUCTION:
    # Rutas para Railway (producción)
    BASE_DIR = Path(__file__).parent
    LOGO_PATH = BASE_DIR / "static" / "Creditu.png"
    DATOS_PATH = BASE_DIR / "data" / "MHE Post FirmaV 93.xlsx"
    PLANTILLA_PATH = BASE_DIR / "data" / "Certificados Prepagos & Portabilidad mutuo habitacional.xlsm"
    UF_PATH = BASE_DIR / "data" / "Valor UF.xlsx"
    SALIDA_DIR = BASE_DIR / "temp_certificates"
else:
    # Rutas para desarrollo local - AJUSTA ESTAS RUTAS
    # Ejemplo para Windows (ajusta según tu configuración):
    LOGO_PATH = r"C:\Users\TuUsuario\Desktop\Creditu.png"
    DATOS_PATH = r"C:\ruta\a\tu\base\de\datos\MHE Post FirmaV 93.xlsx"
    PLANTILLA_PATH = r"C:\ruta\a\tu\plantilla\Certificados Prepagos & Portabilidad mutuo habitacional.xlsm"
    UF_PATH = r"C:\ruta\a\tu\archivo\Valor UF.xlsx"
    SALIDA_DIR = Path(r"C:\ruta\a\tu\directorio\de\salida")
    
    # Alternativamente, puedes usar variables de entorno:
    # LOGO_PATH = os.environ.get('LOGO_PATH', r"C:\ruta\por\defecto\Creditu.png")
    # DATOS_PATH = os.environ.get('DATOS_PATH', r"C:\ruta\por\defecto\datos.xlsx")
    # etc...

# Configuración adicional
TEMP_DIR = Path.cwd() / "temp"
