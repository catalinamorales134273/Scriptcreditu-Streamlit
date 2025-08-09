# 🚀 Guía de Configuración - Creditú en Windows

## 📋 Paso a Paso para Configurar tu Aplicación

### 1. ✅ Verificar que las Dependencias estén Instaladas

Ya tienes todo instalado correctamente:
- ✅ Python 3.13.5
- ✅ Streamlit
- ✅ xlwings
- ✅ pandas
- ✅ openpyxl
- ✅ xlsxwriter

### 2. 🔍 Encontrar tus Archivos de Google Drive

**Opción A: Usar el Explorador de Windows**
1. Abre el Explorador de Windows
2. Busca "Google Drive" en la barra de direcciones
3. Navega hasta tus archivos de Creditú
4. Copia las rutas completas de los archivos

**Opción B: Buscar desde el Escritorio**
1. Presiona `Windows + R`
2. Escribe `cmd` y presiona Enter
3. En la consola, escribe: `dir /s "Creditu.png"`
4. Repite para cada archivo

### 3. 📁 Archivos que Necesitas Encontrar

Busca estos archivos exactos:

1. **`Creditu.png`** - Logo de la empresa
2. **`MHE Post FirmaV 93.xlsx`** - Base de datos de operaciones
3. **`Certificados Prepagos & Portabilidad mutuo habitacional.xlsm`** - Plantilla de certificado
4. **`Valor UF.xlsx`** - Archivo con valores UF

### 4. 🔧 Configurar las Rutas

Una vez que encuentres los archivos, edita `credit_app_windows.py` y actualiza estas líneas:

```python
# Líneas 15-19 en credit_app_windows.py
LOGO_PATH = r"RUTA_COMPLETA_A_TU_LOGO\Creditu.png"
DATOS_PATH = r"RUTA_COMPLETA_A_TU_BASE_DE_DATOS\MHE Post FirmaV 93.xlsx"
PLANTILLA_PATH = r"RUTA_COMPLETA_A_TU_PLANTILLA\Certificados Prepagos & Portabilidad mutuo habitacional.xlsm"
UF_PATH = r"RUTA_COMPLETA_A_TU_ARCHIVO_UF\Valor UF.xlsx"
SALIDA_DIR = Path(r"C:\Users\Catalina Morales\Desktop\CertificadosTemp")
```

### 5. 🎯 Ejecutar la Aplicación

```bash
streamlit run credit_app_windows.py
```

La aplicación se abrirá en: `http://localhost:8501`

### 6. 🔍 Verificar Configuración

La aplicación tiene un panel de configuración que te mostrará:
- ✅ Archivos encontrados
- ❌ Archivos faltantes
- 📝 Sugerencias para solucionar problemas

## 🛠️ Solución de Problemas Comunes

### ❌ Error: "Archivo no encontrado"

**Solución:**
1. Verifica que Google Drive esté sincronizado
2. Asegúrate de que los nombres de archivos sean exactos
3. Copia la ruta completa desde el Explorador de Windows

### ❌ Error: "xlwings no puede abrir Excel"

**Solución:**
1. Instala Microsoft Excel si no lo tienes
2. Cierra todos los archivos Excel abiertos
3. Reinicia la aplicación

### ❌ Error: "No se encontró el ID CMF"

**Solución:**
1. Verifica que el archivo de base de datos esté actualizado
2. Asegúrate de que la columna "Nro Operación CMF" exista
3. Verifica el formato del ID CMF

## 📂 Estructura de Archivos Esperada

```
Google Drive/
├── Otros ordenadores/
│   └── Mi PC/
│       └── Desktop/
│           └── Creditu.png
└── Unidades compartidas/
    ├── Base de Operaciones/
    │   └── MHE Post FirmaV 93.xlsx
    └── Administracion Primaria/
        └── Prepagos y Portabilidad Financiera/
            └── Mutuo habitacional/
                ├── Certificados Prepagos & Portabilidad mutuo habitacional.xlsm
                └── Valor UF.xlsx
```

## 🎨 Personalización

### Cambiar Colores
Edita el CSS en `credit_app_windows.py`:
```css
.titulo-principal {
    color: #00E0DF;  /* Color turquesa */
}
.stButton>button {
    background-color: #EC008C !important;  /* Color magenta */
}
```

### Agregar Nuevos Campos
En la sección de campos:
```python
campos = {
    "E39": "Número de Póliza",
    "E40": "Tasa emisión",
    # Agregar aquí nuevos campos
    "E51": "Nuevo Campo",
}
```

## 📞 Soporte

Si tienes problemas:

1. **Ejecuta el configurador:** `python configurar_rutas.py`
2. **Verifica las rutas** en el panel de configuración de la app
3. **Revisa los logs** en la consola donde ejecutaste Streamlit
4. **Asegúrate** de que Microsoft Excel esté instalado

## 🚀 Próximos Pasos

1. ✅ Encuentra tus archivos de Google Drive
2. ✅ Actualiza las rutas en `credit_app_windows.py`
3. ✅ Ejecuta: `streamlit run credit_app_windows.py`
4. ✅ Prueba con un ID CMF válido
5. ✅ Descarga tu primer certificado

¡Tu aplicación estará lista para generar certificados automáticamente! 🎉
