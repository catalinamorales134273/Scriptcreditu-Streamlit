# 📄 Creditú - Generador de Certificados CMF

Aplicación Streamlit para generar certificados de prepagos y portabilidad financiera por número de operación CMF.

## 🎯 Funcionalidades

- **Generación automática de certificados** basados en ID CMF
- **Integración con Excel** usando xlwings para manipulación de archivos .xlsm
- **Interfaz moderna** con diseño personalizado de Creditú
- **Descarga automática** de certificados generados
- **Validación de datos** y manejo de errores

## 📋 Requisitos Previos

### Software Necesario
- **Python 3.8 o superior**
- **Microsoft Excel** (para xlwings)
- **Google Drive** sincronizado con los archivos de datos

### Archivos Requeridos
La aplicación necesita acceso a los siguientes archivos en Google Drive:

1. **Logo de Creditú**: `Creditu.png`
2. **Base de datos**: `MHE Post FirmaV 93.xlsx`
3. **Plantilla de certificado**: `Certificados Prepagos & Portabilidad mutuo habitacional.xlsm`
4. **Valores UF**: `Valor UF.xlsx`

## 🚀 Instalación Rápida

### Opción 1: Instalación Automática (Recomendada)
```bash
python install_credit_app.py
```

### Opción 2: Instalación Manual
```bash
# 1. Instalar dependencias
pip install -r requeriments.txt

# 2. Verificar instalación
python -c "import streamlit, xlwings, pandas, openpyxl; print('✅ Todas las dependencias instaladas')"
```

## 🎯 Ejecutar la Aplicación

```bash
streamlit run credit_app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

## 📁 Estructura del Proyecto

```
Scriptcreditu/
├── credit_app.py              # 🎯 Aplicación principal de Creditú
├── install_credit_app.py      # 🔧 Script de instalación
├── requeriments.txt           # 📦 Dependencias del proyecto
├── .streamlit/
│   └── config.toml           # ⚙️ Configuración de Streamlit
├── README_Credit_App.md      # 📖 Este archivo
└── [otros archivos Django]   # 🐍 Proyecto Django existente
```

## 🔧 Configuración de Rutas

### Verificar Rutas de Archivos
Antes de usar la aplicación, asegúrate de que las siguientes rutas sean correctas en tu sistema:

```python
# En credit_app.py, verifica estas rutas:
LOGO_PATH = "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Otros ordenadores/Mi PC/Desktop/Creditu.png"
datos_path = "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Unidades compartidas/Base de Operaciones/MHE Post FirmaV 93.xlsx"
plantilla_path = "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Unidades compartidas/Administracion Primaria/Prepagos y Portabilidad Financiera/Mutuos Habitacionales/Certificados Prepagos & Portabilidad mutuo habitacional.xlsm"
uf_path = "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Unidades compartidas/Administracion Primaria/Prepagos y Portabilidad Financiera/Mutuos Habitacionales/Valor UF.xlsx"
```

### Para Windows
Si estás en Windows, las rutas deberían ser algo como:
```python
LOGO_PATH = "C:\\Users\\catalina\\Google Drive\\Otros ordenadores\\Mi PC\\Desktop\\Creditu.png"
```

## 📊 Cómo Usar la Aplicación

### 1. Iniciar la Aplicación
```bash
streamlit run credit_app.py
```

### 2. Ingresar ID CMF
- Escribe el número de operación CMF en el campo de texto
- Ejemplo: `202410280573A033`

### 3. Generar Certificado
- Haz clic en "Generar certificado"
- La aplicación buscará los datos en la base de datos
- Generará automáticamente el certificado usando la plantilla

### 4. Descargar
- Una vez generado, aparecerá un botón de descarga
- El archivo se guardará como `liquidacion_[ID_CMF].xlsm`

## 🔍 Solución de Problemas

### Error: "No se encontró el ID CMF"
- Verifica que el ID CMF esté correctamente escrito
- Asegúrate de que el archivo de base de datos esté actualizado
- Verifica que la columna "Nro Operación CMF" exista en el Excel

### Error: "No se encontró valor UF"
- Verifica que el archivo de valores UF esté actualizado
- Asegúrate de que contenga la fecha de hoy
- Verifica el formato de las columnas de fecha y valor

### Error: "xlwings no puede abrir Excel"
- Asegúrate de tener Microsoft Excel instalado
- Verifica que no haya otros archivos Excel abiertos
- Reinicia la aplicación

### Error: "Archivo no encontrado"
- Ejecuta el script de instalación para verificar rutas
- Asegúrate de que Google Drive esté sincronizado
- Verifica que las rutas en el código sean correctas para tu sistema

## 🛠️ Personalización

### Cambiar Colores y Estilo
Modifica el CSS en `credit_app.py`:
```css
.titulo-principal {
    color: #00E0DF;  /* Color del título */
}
.stButton>button {
    background-color: #EC008C !important;  /* Color del botón */
}
```

### Agregar Nuevos Campos
Para agregar nuevos campos al certificado, modifica la sección de campos en `credit_app.py`:
```python
campos = {
    "E39": "Número de Póliza",
    "E40": "Tasa emisión",
    # Agregar nuevos campos aquí
    "E51": "Nuevo Campo",
}
```

## 📦 Dependencias Principales

- **streamlit**: Framework web para la interfaz
- **xlwings**: Integración con Excel
- **pandas**: Manipulación de datos
- **openpyxl**: Lectura de archivos Excel
- **pathlib**: Manejo de rutas de archivos

## 🔒 Seguridad

- Los archivos temporales se eliminan automáticamente
- Los certificados se guardan en una carpeta temporal local
- No se almacenan datos sensibles en la aplicación

## 📞 Soporte

Para problemas específicos:
1. Ejecuta `python install_credit_app.py` para diagnóstico
2. Verifica que todas las rutas de archivos sean correctas
3. Asegúrate de que Google Drive esté sincronizado
4. Verifica que Microsoft Excel esté instalado y funcionando

## 🎨 Características de la Interfaz

- **Diseño responsive** que se adapta a diferentes pantallas
- **Colores corporativos** de Creditú (turquesa y magenta)
- **Animaciones suaves** en botones y elementos
- **Mensajes informativos** para guiar al usuario
- **Manejo de errores** con mensajes claros

## 🔄 Actualizaciones

Para actualizar la aplicación:
1. Descarga la nueva versión
2. Ejecuta `python install_credit_app.py` para verificar dependencias
3. Reinicia la aplicación con `streamlit run credit_app.py`
