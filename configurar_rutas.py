#!/usr/bin/env python3
"""
Script para configurar las rutas correctas de la aplicación Creditú en Windows
"""

import os
import glob
from pathlib import Path

def buscar_archivo_google_drive(nombre_archivo, directorio_base=None):
    """Busca un archivo en Google Drive"""
    if directorio_base is None:
        # Rutas comunes de Google Drive en Windows
        posibles_rutas = [
            r"C:\Users\Catalina Morales\Google Drive",
            r"C:\Users\Catalina Morales\GoogleDrive",
            r"C:\Users\Catalina Morales\OneDrive",
            r"C:\Users\Catalina Morales\Desktop\Google Drive",
        ]
    else:
        posibles_rutas = [directorio_base]
    
    for ruta_base in posibles_rutas:
        if os.path.exists(ruta_base):
            # Buscar recursivamente
            patron = os.path.join(ruta_base, "**", nombre_archivo)
            archivos_encontrados = glob.glob(patron, recursive=True)
            if archivos_encontrados:
                return archivos_encontrados[0]
    
    return None

def configurar_rutas():
    """Configura las rutas de la aplicación"""
    print("🔧 Configurando rutas para la aplicación Creditú...")
    print("=" * 60)
    
    # Archivos que necesitamos encontrar
    archivos_requeridos = {
        "Creditu.png": "Logo de Creditú",
        "MHE Post FirmaV 93.xlsx": "Base de datos de operaciones",
        "Certificados Prepagos & Portabilidad mutuo habitacional.xlsm": "Plantilla de certificado",
        "Valor UF.xlsx": "Archivo de valores UF"
    }
    
    rutas_encontradas = {}
    todas_encontradas = True
    
    for nombre_archivo, descripcion in archivos_requeridos.items():
        print(f"\n🔍 Buscando: {descripcion} ({nombre_archivo})")
        ruta = buscar_archivo_google_drive(nombre_archivo)
        
        if ruta:
            print(f"✅ Encontrado: {ruta}")
            rutas_encontradas[nombre_archivo] = ruta
        else:
            print(f"❌ NO encontrado: {nombre_archivo}")
            todas_encontradas = False
    
    print("\n" + "=" * 60)
    
    if todas_encontradas:
        print("🎉 ¡Todos los archivos fueron encontrados!")
        print("\n📝 Configuración para credit_app_windows.py:")
        print("-" * 40)
        
        # Generar código actualizado
        codigo_actualizado = f'''# Configuración de rutas para Windows
LOGO_PATH = r"{rutas_encontradas['Creditu.png']}"
DATOS_PATH = r"{rutas_encontradas['MHE Post FirmaV 93.xlsx']}"
PLANTILLA_PATH = r"{rutas_encontradas['Certificados Prepagos & Portabilidad mutuo habitacional.xlsm']}"
UF_PATH = r"{rutas_encontradas['Valor UF.xlsx']}"
SALIDA_DIR = Path(r"C:\\Users\\Catalina Morales\\Desktop\\CertificadosTemp")'''
        
        print(codigo_actualizado)
        
        # Crear archivo con la configuración actualizada
        with open("configuracion_rutas.txt", "w", encoding="utf-8") as f:
            f.write("Configuración de rutas encontradas:\n")
            f.write("=" * 40 + "\n")
            f.write(codigo_actualizado)
        
        print(f"\n💾 Configuración guardada en: configuracion_rutas.txt")
        
    else:
        print("⚠️  Algunos archivos no fueron encontrados.")
        print("\n💡 Sugerencias:")
        print("1. Verifica que Google Drive esté sincronizado")
        print("2. Asegúrate de que los archivos existan en Google Drive")
        print("3. Verifica los nombres exactos de los archivos")
        print("4. Si usas OneDrive, ajusta las rutas en el script")
    
    return todas_encontradas, rutas_encontradas

def crear_directorio_salida():
    """Crea el directorio de salida para certificados"""
    directorio_salida = Path(r"C:\Users\Catalina Morales\Desktop\CertificadosTemp")
    try:
        directorio_salida.mkdir(parents=True, exist_ok=True)
        print(f"✅ Directorio de salida creado: {directorio_salida}")
        return True
    except Exception as e:
        print(f"❌ Error al crear directorio: {e}")
        return False

def main():
    """Función principal"""
    print("🚀 Configurador de Rutas - Creditú")
    print("=" * 60)
    
    # Configurar rutas
    todas_encontradas, rutas = configurar_rutas()
    
    # Crear directorio de salida
    print("\n📁 Creando directorio de salida...")
    crear_directorio_salida()
    
    print("\n" + "=" * 60)
    if todas_encontradas:
        print("✅ Configuración completada exitosamente!")
        print("\n🎯 Próximos pasos:")
        print("1. Copia la configuración de arriba a credit_app_windows.py")
        print("2. Ejecuta: streamlit run credit_app_windows.py")
    else:
        print("⚠️  Configuración incompleta.")
        print("   Ajusta las rutas manualmente en credit_app_windows.py")

if __name__ == "__main__":
    main()
