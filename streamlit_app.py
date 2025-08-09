import streamlit as st
import sys
import os

# Agregar el directorio del proyecto Django al path para poder importar modelos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configurar Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Scriptcreditu.settings')

# Importar Django después de configurar el entorno
import django
django.setup()

# Importar la aplicación principal de certificados
exec(open('credit_app_production.py').read())
