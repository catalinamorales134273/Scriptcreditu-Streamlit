import streamlit as st
import pandas as pd
import numpy as np
import sys
import os

# Configurar el path para Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Scriptcreditu.settings')

import django
django.setup()

# Importar modelos de Django
from scriptsoperaciones.models import *

def main():
    st.set_page_config(
        page_title="ScriptCreditu - Operaciones",
        page_icon="📊",
        layout="wide"
    )
    
    st.title("📊 ScriptCreditu - Panel de Operaciones")
    st.markdown("---")
    
    # Sidebar para navegación
    st.sidebar.title("🔧 Navegación")
    opcion = st.sidebar.selectbox(
        "Selecciona una opción:",
        ["Dashboard", "Análisis de Datos", "Reportes", "Configuración"]
    )
    
    if opcion == "Dashboard":
        mostrar_dashboard()
    elif opcion == "Análisis de Datos":
        mostrar_analisis()
    elif opcion == "Reportes":
        mostrar_reportes()
    elif opcion == "Configuración":
        mostrar_configuracion()

def mostrar_dashboard():
    st.header("📈 Dashboard Principal")
    
    # Crear columnas para métricas
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(label="Total Operaciones", value="1,234", delta="12%")
    
    with col2:
        st.metric(label="Operaciones Activas", value="567", delta="-3%")
    
    with col3:
        st.metric(label="Tasa de Éxito", value="94.2%", delta="2.1%")
    
    with col4:
        st.metric(label="Ingresos", value="$45,678", delta="8.5%")
    
    # Gráfico de ejemplo
    st.subheader("📊 Tendencias Mensuales")
    datos = pd.DataFrame({
        'Mes': ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun'],
        'Operaciones': [120, 150, 180, 200, 220, 250],
        'Ingresos': [10000, 12000, 15000, 18000, 20000, 25000]
    })
    
    st.line_chart(datos.set_index('Mes'))

def mostrar_analisis():
    st.header("🔍 Análisis de Datos")
    
    # Subir archivo
    archivo = st.file_uploader("Subir archivo CSV para análisis", type=['csv'])
    
    if archivo is not None:
        df = pd.read_csv(archivo)
        st.write("### Vista previa de los datos:")
        st.dataframe(df.head())
        
        # Análisis básico
        st.write("### Estadísticas descriptivas:")
        st.dataframe(df.describe())
        
        # Gráficos
        if len(df.columns) >= 2:
            st.write("### Gráfico de dispersión:")
            x_col = st.selectbox("Selecciona columna X:", df.columns)
            y_col = st.selectbox("Selecciona columna Y:", df.columns)
            
            if x_col and y_col:
                st.scatter_chart(df, x=x_col, y=y_col)

def mostrar_reportes():
    st.header("📋 Generación de Reportes")
    
    # Opciones de reporte
    tipo_reporte = st.selectbox(
        "Tipo de reporte:",
        ["Reporte Mensual", "Reporte Trimestral", "Reporte Anual", "Reporte Personalizado"]
    )
    
    if tipo_reporte == "Reporte Personalizado":
        fecha_inicio = st.date_input("Fecha de inicio")
        fecha_fin = st.date_input("Fecha de fin")
    
    # Generar reporte
    if st.button("Generar Reporte"):
        with st.spinner("Generando reporte..."):
            # Aquí iría la lógica para generar el reporte
            st.success("Reporte generado exitosamente!")
            
            # Ejemplo de reporte
            reporte_data = pd.DataFrame({
                'Métrica': ['Operaciones Totales', 'Operaciones Exitosas', 'Tasa de Éxito'],
                'Valor': [1234, 1162, '94.2%']
            })
            st.dataframe(reporte_data)

def mostrar_configuracion():
    st.header("⚙️ Configuración")
    
    # Configuraciones de la aplicación
    st.subheader("Configuración General")
    
    # Parámetros configurables
    intervalo_actualizacion = st.slider(
        "Intervalo de actualización (segundos):",
        min_value=5,
        max_value=300,
        value=30,
        step=5
    )
    
    modo_oscuro = st.checkbox("Modo oscuro")
    
    # Configuración de notificaciones
    st.subheader("Notificaciones")
    email_notificaciones = st.checkbox("Activar notificaciones por email")
    if email_notificaciones:
        email = st.text_input("Email para notificaciones:")
    
    # Guardar configuración
    if st.button("Guardar Configuración"):
        st.success("Configuración guardada exitosamente!")

if __name__ == "__main__":
    main()
