# Configuración para Desarrollo Local

## Pasos para configurar el entorno de desarrollo

### 1. Clonar el repositorio
```bash
git clone [url-del-repositorio]
cd Scriptcreditu
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Configurar rutas privadas
1. Copia el archivo de ejemplo:
   ```bash
   cp config_example.py config.py
   ```

2. Edita `config.py` con tus rutas personales:
   ```python
   # Ejemplo para Windows:
   LOGO_PATH = r"C:\tu\ruta\Creditu.png"
   DATOS_PATH = r"C:\tu\ruta\MHE Post FirmaV 93.xlsx"
   PLANTILLA_PATH = r"C:\tu\ruta\Certificados Prepagos & Portabilidad mutuo habitacional.xlsm"
   UF_PATH = r"C:\tu\ruta\Valor UF.xlsx"
   SALIDA_DIR = Path(r"C:\tu\ruta\salida")
   ```

### 4. Archivos necesarios
Asegúrate de tener estos archivos en las rutas configuradas:
- `Creditu.png` - Logo de la aplicación
- `MHE Post FirmaV 93.xlsx` - Base de datos de operaciones
- `Certificados Prepagos & Portabilidad mutuo habitacional.xlsm` - Plantilla Excel
- `Valor UF.xlsx` - Valores UF actualizados

### 5. Ejecutar la aplicación

#### Opción 1: Solo Streamlit
```bash
streamlit run streamlit_app.py
```

#### Opción 2: Django + Streamlit
```bash
# Terminal 1 - Django
python manage.py runserver

# Terminal 2 - Streamlit  
streamlit run streamlit_app.py
```

## Seguridad

⚠️ **IMPORTANTE**: 
- El archivo `config.py` contiene rutas privadas y NO debe subirse al repositorio
- Está incluido en `.gitignore` para evitar commits accidentales
- Solo sube `config_example.py` como referencia

## Estructura de archivos

```
Scriptcreditu/
├── config_example.py       # Plantilla de configuración (SÍ se sube)
├── config.py              # Tu configuración personal (NO se sube)
├── config_railway.py      # Configuración para Railway (SÍ se sube)
├── credit_app_production.py # Aplicación principal
├── streamlit_app.py       # Punto de entrada Streamlit
└── ...
```

## Troubleshooting

### Error: "No se encontró el archivo config.py"
- Asegúrate de haber copiado `config_example.py` a `config.py`
- Verifica que `config.py` esté en el directorio raíz del proyecto

### Error: "Archivo no encontrado"
- Verifica que las rutas en `config.py` sean correctas
- Asegúrate de que los archivos existan en las ubicaciones especificadas
- En Windows, usa rutas absolutas con `r"C:\ruta\archivo.ext"`

### Problemas con xlwings
- Asegúrate de tener Microsoft Excel instalado
- xlwings requiere Excel para funcionar (no funciona solo con archivos)
