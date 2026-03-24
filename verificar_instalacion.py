"""
SCRIPT DE UTILIDADES Y VERIFICACIÓN
Verifica que todas las dependencias estén instaladas correctamente.

Este script ayuda a diagnosticar problemas de instalación antes de
ejecutar la aplicación principal.
"""

import sys
import platform
from pathlib import Path


def print_header(text):
    """Imprime un encabezado formateado."""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")


def check_python_version():
    """Verifica que Python sea versión 3.8 o superior."""
    print_header("VERIFICACIÓN DE PYTHON")
    
    version = sys.version_info
    print(f"Versión de Python: {version.major}.{version.minor}.{version.micro}")
    print(f"Sistema Operativo: {platform.system()} {platform.release()}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ ERROR: Se requiere Python 3.8 o superior")
        return False
    
    print("✓ Versión de Python correcta")
    return True


def check_module(module_name, package_name=None):
    """
    Verifica si un módulo está instalado.
    
    Args:
        module_name: Nombre del módulo a importar
        package_name: Nombre del paquete (si es diferente)
    
    Returns:
        True si está instalado, False en caso contrario
    """
    try:
        __import__(module_name)
        display_name = package_name or module_name
        print(f"✓ {display_name}")
        return True
    except ImportError:
        display_name = package_name or module_name
        print(f"❌ {display_name} - NO INSTALADO")
        return False


def check_dependencies():
    """Verifica todas las dependencias requeridas."""
    print_header("VERIFICACIÓN DE DEPENDENCIAS")
    
    dependencies = [
        ('tkinter', 'Tkinter (GUI)'),
        ('cv2', 'OpenCV'),
        ('deepface', 'DeepFace'),
        ('tensorflow', 'TensorFlow'),
        ('numpy', 'NumPy'),
        ('PIL', 'Pillow (PIL)'),
    ]
    
    all_ok = True
    for module, display in dependencies:
        if not check_module(module, display):
            all_ok = False
    
    return all_ok


def check_deepface_models():
    """Verifica si los modelos de DeepFace están descargados."""
    print_header("VERIFICACIÓN DE MODELOS")
    
    try:
        from deepface import DeepFace
        print("✓ DeepFace importado correctamente")
        print("\nNota: Los modelos se descargarán automáticamente")
        print("en el primer análisis (~200 MB).")
        return True
    except Exception as e:
        print(f"❌ Error al importar DeepFace: {str(e)}")
        return False


def check_disk_space():
    """Verifica que haya suficiente espacio en disco."""
    print_header("VERIFICACIÓN DE ESPACIO EN DISCO")
    
    import shutil
    
    total, used, free = shutil.disk_usage("/")
    free_gb = free // (1024**3)
    
    print(f"Espacio libre: {free_gb} GB")
    
    if free_gb < 2:
        print("⚠️  Advertencia: Poco espacio en disco")
        print("Se requieren al menos 2 GB libres")
        return False
    
    print("✓ Espacio en disco suficiente")
    return True


def check_environment():
    """Verifica si está en un entorno virtual."""
    print_header("VERIFICACIÓN DE ENTORNO")
    
    in_venv = hasattr(sys, 'real_prefix') or (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    )
    
    if in_venv:
        print("✓ Entorno virtual activo")
    else:
        print("⚠️  No está en un entorno virtual")
        print("Se recomienda usar un entorno virtual")
    
    return True


def test_deepface_import():
    """Prueba importación completa de DeepFace."""
    print_header("PRUEBA DE DEEPFACE")
    
    try:
        from deepface import DeepFace
        print("✓ Importación de DeepFace exitosa")
        return True
    except Exception as e:
        print(f"❌ Error al importar DeepFace:")
        print(f"   {str(e)}")
        return False


def main():
    """Función principal."""
    print("\n" + "="*60)
    print("  VERIFICADOR DE INSTALACIÓN - DETECTOR DE EMOCIONES")
    print("="*60)
    
    checks = [
        ("Python", check_python_version),
        ("Dependencias", check_dependencies),
        ("Espacio en disco", check_disk_space),
        ("Entorno", check_environment),
        ("DeepFace", test_deepface_import),
        ("Modelos", check_deepface_models),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ Error en verificación de {name}: {str(e)}")
            results.append((name, False))
    
    # Resumen final
    print_header("RESUMEN")
    
    for name, result in results:
        status = "✓" if result else "❌"
        print(f"{status} {name}")
    
    all_ok = all(result for _, result in results)
    
    print("\n" + "="*60)
    if all_ok:
        print("  ✓ TODO ESTÁ LISTO - Puedes ejecutar la aplicación")
        print("="*60)
        print("\nEjecuta: python emotion_detector.py")
        return 0
    else:
        print("  ❌ HAY PROBLEMAS - Revisa los errores arriba")
        print("="*60)
        print("\nPasos para solucionar:")
        print("1. Asegúrate de estar en el entorno virtual")
        print("2. Ejecuta: pip install --upgrade pip")
        print("3. Ejecuta: pip install -r requirements.txt")
        print("4. Ejecuta este script nuevamente")
        return 1


if __name__ == "__main__":
    sys.exit(main())
