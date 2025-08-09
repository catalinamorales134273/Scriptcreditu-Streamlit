import streamlit as st
import os
import pandas as pd
import tempfile
import shutil
from datetime import datetime, date
from pathlib import Path
import sys

# Configurar página con título y favicon personalizado
st.set_page_config(
    page_title="Creditú",
    page_icon="📄",
    layout="wide"
)

# Importar configuración de rutas
IS_RAILWAY = os.environ.get('RAILWAY_ENVIRONMENT') is not None

if IS_RAILWAY:
    # En Railway, usar configuración de producción
    from config_railway import IS_PRODUCTION, LOGO_PATH, DATOS_PATH, PLANTILLA_PATH, UF_PATH, SALIDA_DIR
    st.info("🚀 Ejecutándose en Railway")
else:
    # En desarrollo local, usar config.py privado
    try:
        from config import IS_PRODUCTION, LOGO_PATH, DATOS_PATH, PLANTILLA_PATH, UF_PATH, SALIDA_DIR
        st.success("✅ Configuración local cargada desde config.py")
    except ImportError:
        st.error("❌ No se encontró el archivo config.py")
        st.info("💡 Crea el archivo config.py copiando config_example.py y ajustando las rutas")
        st.info("📁 El archivo config.py debe contener tus rutas personales y NO se sube al repositorio")
        st.stop()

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
        .custom-download button {{
            background-color: #EC008C !important;
            color: white !important;
            padding: 0.6em 1.5em;
            border-radius: 30px;
            font-weight: bold;
            font-size: 16px;
            border: none;
        }}
        .custom-download button:hover {{
            background-color: #c70074 !important;
        }}
        .info-box {{
            background-color: #f0f8ff;
            border: 1px solid #00E0DF;
            border-radius: 10px;
            padding: 15px;
            margin: 10px 0;
        }}
    </style>
""", unsafe_allow_html=True)

# Mostrar logo
if os.path.exists(LOGO_PATH):
    st.image(LOGO_PATH, width=160)
else:
    st.warning("⚠️ Logo no encontrado. Verifica la ruta del logo.")

st.markdown('<div class="titulo-principal">📄 Certificado por N.º de Operación CMF</div>', unsafe_allow_html=True)

# Información de configuración
with st.expander("🔧 Configuración de Archivos"):
    st.markdown(f"""
    <div class="info-box">
    <strong>Entorno:</strong> {'Producción (Railway)' if IS_RAILWAY else 'Desarrollo Local'}<br>
    <strong>Archivos necesarios:</strong><br>
    • Logo: <code>Creditu.png</code><br>
    • Base de datos: <code>MHE Post FirmaV 93.xlsx</code><br>
    • Plantilla: <code>Certificados Prepagos & Portabilidad mutuo habitacional.xlsm</code><br>
    • Valores UF: <code>Valor UF.xlsx</code>
    </div>
    """, unsafe_allow_html=True)
    
    # Verificar archivos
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
            st.error(f"❌ {nombre}: NO encontrado en {ruta}")
            archivos_ok = False
    
    if not archivos_ok:
        if IS_RAILWAY:
            st.warning("⚠️ En producción, los archivos deben estar en el directorio 'data/' del proyecto.")
        else:
            st.warning("⚠️ Algunos archivos no están disponibles. Ajusta las rutas en config.py")

id_cmf = st.text_input("ID CMF", placeholder="Ej: 202410280573A033", label_visibility="collapsed")
nombre_archivo = None

if st.button("Generar certificado"):
    if not id_cmf.strip():
        st.warning("Ingresa un ID CMF válido.")
    elif not archivos_ok:
        st.error("❌ No se pueden generar certificados porque faltan archivos necesarios.")
    elif IS_RAILWAY:
        st.error("❌ La funcionalidad de xlwings no está disponible en producción (Railway).")
        st.info("💡 xlwings requiere Microsoft Excel que no está disponible en servidores Linux.")
        st.info("🔄 Considera usar openpyxl para manipulación de archivos Excel en producción.")
    else:
        with st.spinner("Generando certificado..."):
            try:
                # Import xlwings only in development
                import xlwings as xw
                
                # Crear directorio de salida
                SALIDA_DIR.mkdir(parents=True, exist_ok=True)

                # Leer base de datos
                df = pd.read_excel(DATOS_PATH)
                df.columns = df.columns.str.strip()
                cliente_df = df[df["Nro Operación CMF"].astype(str).str.strip() == id_cmf.strip()]
                
                if cliente_df.empty:
                    raise ValueError("No se encontró el ID CMF en la base de datos.")
                
                datos = cliente_df.iloc[0]
                nombre = datos["Nombre"].strip()
                rut = datos["Rut"].strip()

                st.markdown(f"**Cliente:** {nombre} - {rut}")

                # Leer valores UF
                uf_df = pd.read_excel(UF_PATH)
                uf_df.columns = uf_df.columns.str.strip()
                fecha_col, valor_col = uf_df.columns[:2]
                uf_df[fecha_col] = pd.to_datetime(uf_df[fecha_col], errors='coerce')
                today = pd.to_datetime(date.today())
                uf_valor = uf_df.loc[uf_df[fecha_col] == today, valor_col].values
                
                if len(uf_valor) == 0:
                    raise ValueError("No se encontró valor UF para la fecha exacta de hoy.")
                
                uf_val = float(str(uf_valor[0]).replace(",", "."))

                # Crear archivo temporal
                tmp_macro = Path(tempfile.gettempdir()) / f"temp_macro_{os.getpid()}.xlsm"
                shutil.copy2(PLANTILLA_PATH, tmp_macro)

                # Procesar con xlwings
                app = xw.App(visible=False)
                app.display_alerts = False
                app.screen_updating = False
                
                try:
                    wb = app.books.open(str(tmp_macro))
                    sht = wb.sheets["Inputs"]
                    
                    # Llenar datos básicos
                    sht.range("D5").value = nombre
                    sht.range("D6").value = rut
                    sht.range("D9").value = uf_val
                    sht.range("E12").value = id_cmf
                    sht.range("E13").value = datos.get("Fecha Repertorio", "")
                    
                    # Calcular años del crédito (columna "Plazo Meses" / 12)
                    meses_credito = datos.get("Plazo Meses", 0)  # Columna "Plazo Meses"
                    if pd.notna(meses_credito) and meses_credito > 0:
                        años_credito = float(meses_credito) / 12
                        sht.range("E14").value = años_credito
                    else:
                        sht.range("E14").value = ""
                    
                    sht.range("E16").value = "Sí" if pd.notna(datos.get("Valor Subsidio")) else "No"
                    
                    c_date = datos.get("Fecha firma Codeudor-Cotitular")
                    sht.range("E17").value = "Sí" if pd.notna(c_date) and str(c_date).strip().lower() != "no aplica" else "No"

                    # Llenar campos adicionales
                    campos = {
                        "E39": "Número de Póliza",
                        "E40": "Tasa emisión",
                        "E41": "CAE",
                        "E45": "Repertorio",
                        "E46": "Notaría",
                        "E47": "Fojas (Hipoteca Propiedad CBR)",
                        "E48": "Numero (Hipoteca Propiedad CBR)",
                        "E49": "Año (Hipoteca propiedad CBR)",
                        "E50": "CBR"
                    }
                    
                    for cell, col in campos.items():
                        sht.range(cell).value = datos.get(col, "")

                    # Guardar archivo
                    nombre_archivo = SALIDA_DIR / f"liquidacion_{id_cmf}.xlsm"
                    wb.save(str(nombre_archivo))
                    wb.close()
                    
                finally:
                    app.quit()
                    # Limpiar archivo temporal
                    if os.path.exists(tmp_macro):
                        os.remove(tmp_macro)

                st.success("✅ Certificado generado con éxito. Puedes descargarlo abajo.")

            except Exception as e:
                st.error(f"❌ Error: {e}")
                st.info("💡 Sugerencias:")
                st.info("• Verifica que Microsoft Excel esté instalado")
                st.info("• Asegúrate de que los archivos de Google Drive estén sincronizados")
                st.info("• Verifica que las rutas en el código sean correctas")

# Descargar archivo
if nombre_archivo and Path(nombre_archivo).exists():
    with open(nombre_archivo, "rb") as file:
        st.markdown("<div class='custom-download'>", unsafe_allow_html=True)
        st.download_button(
            label="⬇️ Descargar Certificado",
            data=file,
            file_name=os.path.basename(nombre_archivo),
            mime="application/vnd.ms-excel.sheet.macroEnabled.12",
            key="descargar_xlsm"
        )
        st.markdown("</div>", unsafe_allow_html=True)

# Información adicional para producción
if IS_RAILWAY:
    st.markdown("---")
    st.info("ℹ️ **Nota para Producción**: Esta aplicación está configurada para Railway pero requiere archivos Excel específicos y Microsoft Excel para funcionar completamente. Considera implementar una alternativa usando openpyxl para la manipulación de archivos Excel sin dependencias de Microsoft Office.")
