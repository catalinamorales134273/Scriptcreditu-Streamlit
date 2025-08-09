#!/usr/bin/env python3
"""
Script de instalación para la aplicación Creditú
Verifica e instala todas las dependencias necesarias
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command):
    """Ejecuta un comando y retorna el resultado"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def check_python_version():
    """Verifica la versión de Python"""
    print("🐍 Verificando versión de Python...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Error: Se requiere Python 3.8 o superior. Versión actual: {version.major}.{version.minor}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
    return True

def install_dependencies():
    """Instala las dependencias desde requirements.txt"""
    print("\n📦 Instalando dependencias...")
    
    # Verificar si existe el archivo de requerimientos
    if not Path("requeriments.txt").exists():
        print("❌ Error: No se encontró el archivo 'requeriments.txt'")
        return False
    
    # Instalar dependencias
    success, stdout, stderr = run_command(f'"{sys.executable}" -m pip install -r requeriments.txt')
    
    if success:
        print("✅ Dependencias instaladas correctamente")
        return True
    else:
        print(f"❌ Error al instalar dependencias: {stderr}")
        return False

def check_excel_dependencies():
    """Verifica las dependencias específicas para Excel"""
    print("\n📊 Verificando dependencias de Excel...")
    
    try:
        import xlwings
        print("✅ xlwings instalado correctamente")
    except ImportError:
        print("❌ xlwings no está instalado")
        return False
    
    try:
        import openpyxl
        print("✅ openpyxl instalado correctamente")
    except ImportError:
        print("❌ openpyxl no está instalado")
        return False
    
    try:
        import pandas
        print("✅ pandas instalado correctamente")
    except ImportError:
        print("❌ pandas no está instalado")
        return False
    
    return True

def check_file_paths():
    """Verifica que las rutas de archivos existan"""
    print("\n📁 Verificando rutas de archivos...")
    
    # Rutas que necesitas verificar
    paths_to_check = [
        "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Otros ordenadores/Mi PC/Desktop/Creditu.png",
        "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Unidades compartidas/Base de Operaciones/MHE Post FirmaV 93.xlsx",
        "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Unidades compartidas/Administracion Primaria/Prepagos y Portabilidad Financiera/Mutuos Habitacionales/Certificados Prepagos & Portabilidad mutuo habitacional.xlsm",
        "/Users/catalina/Library/CloudStorage/GoogleDrive-camorales@creditu.com/Unidades compartidas/Administracion Primaria/Prepagos y Portabilidad Financiera/Mutuos Habitacionales/Valor UF.xlsx"
    ]
    
    all_paths_exist = True
    for path in paths_to_check:
        if Path(path).exists():
            print(f"✅ {os.path.basename(path)} encontrado")
        else:
            print(f"❌ {os.path.basename(path)} NO encontrado en: {path}")
            all_paths_exist = False
    
    return all_paths_exist

def create_directories():
    """Crea directorios necesarios"""
    print("\n📂 Creando directorios necesarios...")
    
    directories = [
        "/Users/catalina/CertificadosTemp",
        ".streamlit"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✅ Directorio creado/verificado: {directory}")

def main():
    """Función principal de instalación"""
    print("🚀 Iniciando instalación de la aplicación Creditú...")
    print("=" * 50)
    
    # Verificar versión de Python
    if not check_python_version():
        sys.exit(1)
    
    # Instalar dependencias
    if not install_dependencies():
        sys.exit(1)
    
    # Verificar dependencias de Excel
    if not check_excel_dependencies():
        print("\n🔧 Intentando instalar dependencias faltantes...")
        run_command(f'"{sys.executable}" -m pip install xlwings openpyxl pandas')
        if not check_excel_dependencies():
            sys.exit(1)
    
    # Crear directorios
    create_directories()
    
    # Verificar rutas de archivos
    if not check_file_paths():
        print("\n⚠️  ADVERTENCIA: Algunos archivos no fueron encontrados.")
        print("   Asegúrate de que las rutas en el código sean correctas para tu sistema.")
    
    print("\n" + "=" * 50)
    print("✅ Instalación completada!")
    print("\n🎯 Para ejecutar la aplicación:")
    print("   streamlit run credit_app.py")
    print("\n📖 Para más información, consulta README_Streamlit.md")

if __name__ == "__main__":
    main()
