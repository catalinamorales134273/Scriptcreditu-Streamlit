# ScriptCreditu - Integración Streamlit con Django

Este proyecto integra una aplicación Django existente con Streamlit para crear dashboards y análisis interactivos.

## 📋 Requisitos Previos

- Python 3.8 o superior
- Django 5.1.2
- Streamlit 1.28.1

## 🚀 Instalación

1. **Instalar dependencias:**
   ```bash
   pip install -r requeriments.txt
   ```

2. **Configurar la base de datos Django (si no está configurada):**
   ```bash
   python manage.py migrate
   ```

## 🎯 Ejecutar la Aplicación

### Opción 1: Aplicación Streamlit Principal
```bash
streamlit run streamlit_app.py
```

### Opción 2: Script de Operaciones
```bash
streamlit run scripts/streamlit_script.py
```

## 📁 Estructura del Proyecto

```
Scriptcreditu/
├── manage.py                 # Django management
├── requeriments.txt          # Dependencias del proyecto
├── streamlit_app.py          # Aplicación Streamlit principal
├── .streamlit/
│   └── config.toml          # Configuración de Streamlit
├── scripts/
│   └── streamlit_script.py  # Script de operaciones
├── Scriptcreditu/           # Configuración Django
└── scriptsoperaciones/      # App Django
```

## 🔧 Configuración

### Variables de Entorno
Asegúrate de que las siguientes variables estén configuradas:
- `DJANGO_SETTINGS_MODULE=Scriptcreditu.settings`

### Base de Datos
La aplicación Streamlit se conecta a la misma base de datos que Django. Asegúrate de que:
1. La base de datos esté configurada en `settings.py`
2. Las migraciones estén aplicadas
3. Tengas datos de prueba si es necesario

## 📊 Características de la Aplicación

### Dashboard Principal
- Métricas en tiempo real
- Gráficos interactivos
- Navegación por sidebar

### Análisis de Datos
- Carga de archivos CSV
- Análisis estadístico
- Visualizaciones dinámicas

### Reportes
- Generación de reportes personalizados
- Exportación de datos
- Filtros por fecha

### Configuración
- Parámetros de la aplicación
- Configuración de notificaciones
- Personalización de la interfaz

## 🛠️ Desarrollo

### Agregar Nuevas Funcionalidades
1. Crea nuevos archivos en el directorio `scripts/`
2. Importa los modelos de Django según sea necesario
3. Usa la estructura de funciones modular

### Personalizar la Interfaz
- Modifica `streamlit_app.py` para cambios globales
- Edita `scripts/streamlit_script.py` para funcionalidades específicas
- Ajusta `.streamlit/config.toml` para configuración del servidor

## 🔍 Solución de Problemas

### Error de Importación de Django
Si encuentras errores al importar modelos de Django:
1. Verifica que `DJANGO_SETTINGS_MODULE` esté configurado
2. Asegúrate de que `django.setup()` se ejecute antes de importar modelos
3. Verifica que el path del proyecto esté en `sys.path`

### Error de Base de Datos
1. Verifica la configuración de la base de datos en `settings.py`
2. Ejecuta `python manage.py migrate`
3. Verifica que la base de datos esté accesible

## 📞 Soporte

Para problemas específicos:
1. Revisa los logs de Streamlit en la consola
2. Verifica la configuración de Django
3. Asegúrate de que todas las dependencias estén instaladas

## 🎨 Personalización

La aplicación está diseñada para ser fácilmente personalizable:
- Modifica las funciones en `streamlit_script.py`
- Agrega nuevos modelos de Django según sea necesario
- Personaliza los gráficos y visualizaciones
- Ajusta el diseño y la navegación
