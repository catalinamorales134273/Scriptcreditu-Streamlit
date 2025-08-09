import streamlit as st
import os
import pandas as pd
import xlwings as xw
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

# Ruta del logo (asegúrate de que exista en tu máquina)
LOGO_PATH = "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Otros ordenadores/Mi PC/Desktop/Creditu.png"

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
    </style>
""", unsafe_allow_html=True)

# Mostrar logo
if os.path.exists(LOGO_PATH):
    st.image(LOGO_PATH, width=160)

st.markdown('<div class="titulo-principal">📄 Certificado por N.º de Operación CMF</div>', unsafe_allow_html=True)

id_cmf = st.text_input("ID CMF", placeholder="Ej: 202410280573A033", label_visibility="collapsed")
pdf_path = None
nombre_archivo = None

if st.button("Generar certificado"):
    if not id_cmf.strip():
        st.warning("Ingresa un ID CMF válido.")
    else:
        with st.spinner("Generando certificado..."):
            try:
                datos_path = "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Unidades compartidas/Base de Operaciones/MHE Post FirmaV 93.xlsx"
                plantilla_path = "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Unidades compartidas/Administracion Primaria/Prepagos y Portabilidad Financiera/Mutuos Habitacionales/Certificados Prepagos & Portabilidad mutuo habitacional.xlsm"
                uf_path = "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Unidades compartidas/Administracion Primaria/Prepagos y Portabilidad Financiera/Mutuos Habitacionales/Valor UF.xlsx"
                salida_dir = Path("/Users/catalina/CertificadosTemp")  # Ruta local segura
                salida_dir.mkdir(parents=True, exist_ok=True)

                df = pd.read_excel(datos_path)
                df.columns = df.columns.str.strip()
                cliente_df = df[df["Nro Operación CMF"].astype(str).str.strip() == id_cmf.strip()]
                if cliente_df.empty:
                    raise ValueError("No se encontró el ID CMF en la base de datos.")
                datos = cliente_df.iloc[0]
                nombre = datos["Nombre"].strip()
                rut = datos["Rut"].strip()

                st.markdown(f"**Cliente:** {nombre} - {rut}")

                uf_df = pd.read_excel(uf_path)
                uf_df.columns = uf_df.columns.str.strip()
                fecha_col, valor_col = uf_df.columns[:2]
                uf_df[fecha_col] = pd.to_datetime(uf_df[fecha_col], errors='coerce')
                today = pd.to_datetime(date.today())
                uf_valor = uf_df.loc[uf_df[fecha_col] == today, valor_col].values
                if len(uf_valor) == 0:
                    raise ValueError("No se encontró valor UF para la fecha exacta de hoy.")
                uf_val = float(str(uf_valor[0]).replace(",", "."))

                tmp_macro = Path(tempfile.gettempdir()) / f"temp_macro_{os.getpid()}.xlsm"
                shutil.copy2(plantilla_path, tmp_macro)

                app = xw.App(visible=False)
                app.display_alerts = False
                app.screen_updating = False
                try:
                    wb = app.books.open(str(tmp_macro))
                    sht = wb.sheets["Inputs"]
                    sht.range("D5").value = nombre
                    sht.range("D6").value = rut
                    sht.range("D9").value = uf_val
                    sht.range("E12").value = id_cmf
                    sht.range("E13").value = datos.get("Fecha Repertorio", "")
                    sht.range("E16").value = "Sí" if pd.notna(datos.get("Valor Subsidio")) else "No"
                    c_date = datos.get("Fecha firma Codeudor-Cotitular")
                    sht.range("E17").value = "Sí" if pd.notna(c_date) and str(c_date).strip().lower() != "no aplica" else "No"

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

                    nombre_archivo = salida_dir / f"liquidacion_{id_cmf}.xlsm"
                    wb.save(str(nombre_archivo))
                    wb.close()
                finally:
                    app.quit()
                    os.remove(tmp_macro)

                st.success("✅ Certificado generado con éxito. Puedes descargarlo abajo.")

            except Exception as e:
                st.error(f"❌ Error: {e}")

if nombre_archivo and Path(nombre_archivo).exists():
    with open(nombre_archivo, "rb") as file:
        st.markdown("<div class='custom-download'>", unsafe_allow_html=True)
        st.download_button(
            label="⬇️ Descargar",
            data=file,
            file_name=os.path.basename(nombre_archivo),
            mime="application/vnd.ms-excel.sheet.macroEnabled.12",
            key="descargar_xlsm"
        )
        st.markdown("</div>", unsafe_allow_html=True)
