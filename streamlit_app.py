# Para Streamlit Community Cloud, usar la versión optimizada
import os

# Detectar si estamos en Streamlit Cloud
if 'STREAMLIT_SHARING' in os.environ or 'streamlit.io' in os.environ.get('HOSTNAME', '') or not os.path.exists('config.py'):
    # Usar versión optimizada para Streamlit Cloud
    exec(open('streamlit_cloud_app.py').read())
else:
    # Versión completa para otros entornos
    import sys
    
    # Agregar el directorio del proyecto Django al path para poder importar modelos
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    
    # Configurar Django settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Scriptcreditu.settings')
    
    # Importar Django después de configurar el entorno
    try:
        import django
        django.setup()
    except:
        pass  # Si Django no está disponible, continuar sin él
    
    # Importar la aplicación principal de certificados
    exec(open('credit_app_production.py').read())
