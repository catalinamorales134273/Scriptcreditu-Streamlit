import streamlit as st
import os
import pandas as pd
import tempfile
import shutil
from datetime import datetime, date
from pathlib import Path

# Configurar página con título y favicon personalizado
st.set_page_config(
    page_title="Creditú",
    page_icon="📄",
    layout="wide"
)

# Para Streamlit Cloud, siempre usar configuración de producción simplificada
IS_STREAMLIT_CLOUD = True

# Configuración para Streamlit Cloud
BASE_DIR = Path(__file__).parent
LOGO_PATH = BASE_DIR / "static" / "Creditu.png"
DATOS_PATH = BASE_DIR / "data" / "MHE Post FirmaV 93.xlsx"
PLANTILLA_PATH = BASE_DIR / "data" / "Certificados Prepagos & Portabilidad mutuo habitacional.xlsm"
UF_PATH = BASE_DIR / "data" / "Valor UF.xlsx"
SALIDA_DIR = BASE_DIR / "temp_certificates"

st.markdown(f"""
    <style>
        .titulo-principal {{
            font-size: 30px;
            font-weight: 700;
            color: #00E0DF;
            margin-bottom: 25px;
        }}
        .stTextInput>div>div>input {{
            border: 1px solid #00E0DF;
            background-color: #F5F8FA;
            border-radius: 12px;
            padding: 1em 1.2em;
            font-size: 16px;
            color: black;
        }}
        .stButton>button {{
            background-color: #EC008C !important;
            color: white !important;
            padding: 0.6em 1.5em;
            border-radius: 30px;
            font-weight: bold;
            font-size: 16px;
            border: none;
        }}
        .stButton>button:hover {{
            background-color: #c70074 !important;
        }}
        .custom-download {{
            display: flex;
            justify-content: center;
            margin-top: 30px;
        }}
        .info-box {{
            background-color: #f0f8ff;
            border: 1px solid #00E0DF;
            border-radius: 10px;
            padding: 15px;
            margin: 10px 0;
        }}
        .demo-box {{
            background-color: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
            text-align: center;
        }}
    </style>
""", unsafe_allow_html=True)

# Mostrar logo si existe
if os.path.exists(LOGO_PATH):
    st.image(LOGO_PATH, width=160)
else:
    st.markdown("### 📄 Creditú")

st.markdown('<div class="titulo-principal">📄 Certificado por N.º de Operación CMF</div>', unsafe_allow_html=True)

# Banner de demostración
st.markdown("""
<div class="demo-box">
    <h3>🚀 Demo en Streamlit Community Cloud</h3>
    <p><strong>Esta es una demostración de la aplicación Creditú desplegada en la nube.</strong></p>
    <p>La funcionalidad completa requiere archivos Excel específicos y Microsoft Excel (disponible en versión local).</p>
</div>
""", unsafe_allow_html=True)

# Información de configuración
with st.expander("🔧 Información del Sistema"):
    st.markdown(f"""
    <div class="info-box">
    <strong>Entorno:</strong> Streamlit Community Cloud<br>
    <strong>Repositorio:</strong> GitHub - catalinamorales134273/Scriptcreditu<br>
    <strong>Estado:</strong> Demo/Desarrollo<br><br>
    <strong>Archivos necesarios para funcionalidad completa:</strong><br>
    • Logo: <code>Creditu.png</code><br>
    • Base de datos: <code>MHE Post FirmaV 93.xlsx</code><br>
    • Plantilla: <code>Certificados Prepagos & Portabilidad mutuo habitacional.xlsm</code><br>
    • Valores UF: <code>Valor UF.xlsx</code>
    </div>
    """, unsafe_allow_html=True)
    
    # Verificar archivos (para mostrar el estado)
    archivos_ok = True
    for nombre, ruta in [
        ("Logo", LOGO_PATH),
        ("Base de datos", DATOS_PATH),
        ("Plantilla", PLANTILLA_PATH),
        ("Valores UF", UF_PATH)
    ]:
        if os.path.exists(ruta):
            st.success(f"✅ {nombre}: Encontrado")
        else:
            st.warning(f"⚠️ {nombre}: No disponible en esta demo")
            archivos_ok = False

# Interfaz principal
st.markdown("### Ingresa el ID CMF")
id_cmf = st.text_input("ID CMF", placeholder="Ej: 202410280573A033", label_visibility="collapsed")

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.button("🔍 Procesar Certificado", use_container_width=True):
        if not id_cmf.strip():
            st.warning("⚠️ Por favor, ingresa un ID CMF válido.")
        else:
            with st.spinner("Procesando solicitud..."):
                # Simular procesamiento
                import time
                time.sleep(2)
                
                st.success(f"✅ ID CMF recibido: **{id_cmf}**")
                
                # Mostrar información sobre limitaciones
                st.info("""
                **Funcionalidad en esta demo:**
                
                ✅ **Disponible:**
                - Interfaz de usuario completa
                - Validación de entrada
                - Diseño y estilos corporativos
                - Detección de archivos
                
                ⚠️ **Limitado en la nube:**
                - Procesamiento de archivos Excel con macros (requiere xlwings + Excel)
                - Acceso a archivos de datos corporativos
                - Generación de certificados finales
                
                💡 **Para funcionalidad completa:**
                - Ejecutar localmente con Microsoft Excel
                - Acceso a archivos de datos reales
                - Configuración de rutas personales
                """)

# Información adicional
st.markdown("---")
st.markdown("### 📋 Información del Proyecto")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **🛠️ Tecnologías:**
    - Python 3.x
    - Streamlit
    - Django
    - pandas
    - xlwings (local)
    - openpyxl
    """)

with col2:
    st.markdown("""
    **🌐 Despliegue:**
    - Streamlit Community Cloud
    - GitHub Integration
    - Configuración automática
    - SSL/HTTPS incluido
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p>📄 <strong>Creditú</strong> - Sistema de Certificados CMF</p>
    <p>🚀 Desplegado en Streamlit Community Cloud | 🐙 Código en GitHub</p>
</div>
""", unsafe_allow_html=True)
