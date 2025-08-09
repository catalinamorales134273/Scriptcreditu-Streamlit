# Scriptcreditu - Despliegue en Railway

Este proyecto es una aplicación Django con Streamlit integrado, configurada para desplegarse en Railway.

## Estructura del Proyecto

```
Scriptcreditu/
├── Scriptcreditu/          # Configuración Django
├── scriptsoperaciones/     # App Django
├── static/                 # Archivos estáticos (logo, etc.)
├── data/                   # Archivos Excel (no incluidos en Git)
├── media/                  # Archivos subidos por usuarios
├── temp_certificates/      # Certificados generados temporalmente
├── streamlit_app.py        # Aplicación Streamlit principal
├── credit_app_production.py # Lógica de certificados adaptada
├── requirements.txt        # Dependencias Python
├── Procfile               # Configuración de procesos Railway
├── railway.json           # Configuración Railway
└── manage.py              # Utilidad Django
```

## Configuración para Railway

### 1. Variables de Entorno Necesarias

En Railway, configura las siguientes variables de entorno:

```bash
# Django
SECRET_KEY=tu-clave-secreta-super-segura
DEBUG=False
ALLOWED_HOSTS=tu-dominio.railway.app,*.railway.app

# Base de datos (Railway PostgreSQL)
PGDATABASE=railway
PGUSER=postgres
PGPASSWORD=tu-password-postgresql
PGHOST=containers-us-west-xx.railway.app
PGPORT=5432

# Identificador Railway
RAILWAY_ENVIRONMENT=production
```

### 2. Configuración de Rutas Privadas

**IMPORTANTE**: Las rutas de archivos se configuran de forma privada para proteger información sensible.

#### Para desarrollo local:
1. Copia `config_example.py` a `config.py`
2. Edita `config.py` con tus rutas personales
3. El archivo `config.py` NO se sube al repositorio (está en .gitignore)

#### Archivos requeridos:
Para que la aplicación funcione completamente, necesitas estos archivos:

**En desarrollo local** (ubicación según tu `config.py`):
- `MHE Post FirmaV 93.xlsx` - Base de datos de operaciones
- `Certificados Prepagos & Portabilidad mutuo habitacional.xlsm` - Plantilla Excel
- `Valor UF.xlsx` - Valores UF actualizados
- `Creditu.png` - Logo de la aplicación

**En producción (Railway)** - en los directorios del proyecto:
- `data/MHE Post FirmaV 93.xlsx`
- `data/Certificados Prepagos & Portabilidad mutuo habitacional.xlsm`
- `data/Valor UF.xlsx`
- `static/Creditu.png`

### 3. Limitaciones en Producción

⚠️ **IMPORTANTE**: La funcionalidad de xlwings (manipulación de archivos Excel con macros) no funciona en Railway porque:
- Railway usa contenedores Linux
- xlwings requiere Microsoft Excel (solo Windows/Mac)
- No hay interfaz gráfica disponible

### 4. Alternativas para Producción

Para hacer la aplicación completamente funcional en Railway, considera:

1. **Usar openpyxl**: Reemplazar xlwings con openpyxl para manipulación básica de Excel
2. **Convertir macros**: Reimplementar la lógica de las macros Excel en Python
3. **API externa**: Usar un servicio externo para procesamiento de Excel
4. **Archivos PDF**: Generar certificados en PDF en lugar de Excel

### 5. Comandos de Despliegue

```bash
# 1. Instalar Railway CLI
npm install -g @railway/cli

# 2. Login en Railway
railway login

# 3. Inicializar proyecto
railway init

# 4. Conectar base de datos PostgreSQL
railway add postgresql

# 5. Desplegar
railway up
```

### 6. Estructura de Procesos

El `Procfile` define dos procesos:
- `web`: Servidor Django con Gunicorn
- `streamlit`: Aplicación Streamlit (si necesitas ambos corriendo)

Por defecto, Railway ejecutará el proceso `web`. Para ejecutar Streamlit, cambia el proceso en Railway Dashboard.

### 7. Archivos Estáticos

Los archivos estáticos se sirven usando WhiteNoise, configurado en `settings.py`:
- Archivos CSS, JS, imágenes se sirven automáticamente
- No necesitas configurar un servidor web separado

### 8. Base de Datos

- **Desarrollo**: SQLite (automático)
- **Producción**: PostgreSQL (Railway)

Las migraciones se ejecutan automáticamente en el despliegue.

### 9. Logs y Debugging

Para ver logs en Railway:
```bash
railway logs
```

Para debugging local:
```bash
python manage.py runserver
streamlit run streamlit_app.py
```

## Desarrollo Local

1. Clona el repositorio
2. Instala dependencias: `pip install -r requirements.txt`
3. Configura las rutas en `credit_app_windows.py` (para desarrollo local)
4. Ejecuta: `streamlit run streamlit_app.py`

## Soporte

Para problemas específicos de Railway, consulta:
- [Documentación Railway](https://docs.railway.app/)
- [Railway Discord](https://discord.gg/railway)
