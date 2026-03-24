# 👁️ Detector de Emociones Faciales

Aplicación de escritorio para detectar y analizar emociones faciales en imágenes estáticas usando inteligencia artificial.

## 🎯 Características

- ✅ Detección de emociones faciales automática con DeepFace
- ✅ Interfaz gráfica moderna y fácil de usar
- ✅ Carga de imágenes desde el sistema de archivos
- ✅ Visualización de rostro detectado con bounding box
- ✅ Resultados en español
- ✅ Porcentaje de confianza para cada emoción
- ✅ Manejo robusto de errores
- ✅ Procesamiento asíncrono (no congela la UI)

## 🛠️ Requisitos del Sistema

- **Python 3.8 o superior**
- **Sistema Operativo**: Windows, macOS o Linux
- **Memoria RAM**: Mínimo 4 GB (recomendado 8 GB)
- **Conexión a Internet**: Para la descarga inicial de modelos (solo primera vez)

## 📦 Instalación

### Paso 1: Clonar o descargar el proyecto

```bash
# Si usas Git
git clone <url-del-repositorio>
cd emotion-detector

# O descarga los archivos manualmente
```

### Paso 2: Crear entorno virtual (recomendado)

Es **altamente recomendable** usar un entorno virtual para evitar conflictos de dependencias.

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Paso 3: Instalar dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Nota**: La primera instalación puede tardar algunos minutos debido a la descarga de modelos de TensorFlow y DeepFace.

### Paso 4: Verificar instalación

```bash
python -c "from deepface import DeepFace; print('✓ Instalación correcta')"
```

## 🚀 Ejecución

Una vez instaladas las dependencias, ejecuta la aplicación:

```bash
python emotion_detector.py
```

La ventana de la aplicación debería abrirse automáticamente.

## 📖 Guía de Uso

### 1. **Cargar una imagen**
   - Haz clic en el botón **"📁 CARGAR IMAGEN"**
   - Selecciona una foto del tu computadora
   - La imagen se mostrará en el panel derecho

### 2. **Analizar emociones**
   - Haz clic en el botón **"🔍 ANALIZAR"**
   - La aplicación procesará la imagen
   - Espera a que se complete el análisis

### 3. **Ver resultados**
   - La emoción dominante aparecerá destacada
   - Verás barras con todas las emociones detectadas
   - Cada barra muestra el porcentaje de confianza

### 4. **Repetir**
   - Carga otra imagen y repite el proceso

## 🎨 Emociones Detectadas

La aplicación puede detectar 7 emociones principales:

| Emoción | Emoji | Color |
|---------|-------|-------|
| Enojado | 😠 | Rojo |
| Disgustado | 🤢 | Púrpura |
| Asustado | 😨 | Azul |
| Feliz | 😊 | Amarillo |
| Neutral | 😐 | Gris |
| Triste | 😢 | Azul oscuro |
| Sorprendido | 😲 | Naranja |

## ⚙️ Especificaciones Técnicas

### Arquitectura del Código

```
emotion_detector.py
├── EmotionDetectionApp (Clase principal)
│   ├── __init__() - Inicialización
│   ├── _setup_styles() - Configuración visual
│   ├── _build_ui() - Construcción de interfaz
│   ├── _load_image() - Carga de imágenes
│   ├── _analyze_image() - Análisis (hilo separado)
│   ├── _process_image() - Procesamiento con DeepFace
│   ├── _process_results() - Procesamiento de resultados
│   └── _create_emotion_bar() - Visualización de emociones
└── main() - Punto de entrada
```

### Principios de Diseño

- **Alta Cohesión**: Cada método tiene una responsabilidad clara
- **Bajo Acoplamiento**: Uso de métodos privados y variables de instancia
- **Manejo de Errores**: Try-catch en operaciones críticas
- **Threading**: Procesamiento en hilo separado para mantener UI responsiva
- **Comentarios**: Código documentado con docstrings

### Dependencias

| Librería | Versión | Propósito |
|----------|---------|----------|
| deepface | 0.0.75 | Detección de emociones con IA |
| opencv-python | 4.8.1.78 | Procesamiento de imágenes |
| tensorflow | 2.14.0 | Motor de aprendizaje profundo |
| numpy | 1.24.3 | Operaciones numéricas |
| Pillow | 10.0.0 | Procesamiento de imágenes PIL |

## 🐛 Solución de Problemas

### Problema: "ModuleNotFoundError: No module named 'deepface'"

**Solución:**
```bash
# Asegúrate de que el entorno virtual está activo
pip install deepface
```

### Problema: "No se detectó rostro en la imagen"

**Soluciones:**
- Usa imágenes con buena iluminación
- Asegúrate de que el rostro sea visible
- El rostro debe ocupar una parte significativa de la imagen
- Intenta con fotos de mayor resolución

### Problema: "CUDA_OUT_OF_MEMORY"

**Solución:**
- Usa imágenes de menor resolución
- Asegúrate de tener suficiente RAM disponible
- Cierra otras aplicaciones

### Problema: La aplicación es lenta

**Soluciones:**
- Primera ejecución es más lenta (descarga modelos)
- Usa imágenes de ~1-2 MB
- En Linux/Mac, verifica que tengas GPU disponible

### Problema: Error en Windows con TensorFlow

**Solución:**
```bash
pip install tensorflow-cpu
```

## 💡 Tips de Uso

1. **Imágenes óptimas:**
   - Rostro visible y bien iluminado
   - Resolución: 640x480 o superior
   - Formato: JPG, PNG, BMP, TIFF

2. **Mejores resultados:**
   - Fotos frontales dan mejores resultados
   - Evita ángulos extremos
   - Luz frontal es preferible

3. **Rendimiento:**
   - Primera ejecución descarga modelos (~200 MB)
   - Análisis posteriores son más rápidos
   - Guarda las imágenes localmente para análisis rápido

## 📁 Estructura de Archivos

```
proyecto/
├── emotion_detector.py    # Aplicación principal
├── requirements.txt       # Dependencias
└── README.md             # Este archivo
```

## 🔒 Privacidad

- ✅ Las imágenes se procesan localmente
- ✅ No se envía información a servidores externos
- ✅ Los datos no se guardan automáticamente
- ✅ Control total sobre tus imágenes

## 📝 Licencia

Este proyecto está disponible bajo licencia MIT.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Para cambios significativos:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 🆘 Soporte

Si encuentras problemas:

1. Verifica que tienes Python 3.8+
2. Recrea el entorno virtual
3. Reinstala las dependencias
4. Consulta la sección de "Solución de Problemas"

## 🚀 Mejoras Futuras

- [ ] Detección en video en tiempo real
- [ ] Análisis de múltiples rostros
- [ ] Exportación de reportes
- [ ] Historial de análisis
- [ ] Aplicación web

## 👨‍💻 Autor

Desarrollado como aplicación de escritorio Python con fines educativos y de demostración.

---

**¿Preguntas?** Revisa la documentación oficial:
- [DeepFace GitHub](https://github.com/serengalp/deepface)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Tkinter Tutorial](https://docs.python.org/3/library/tkinter.html)

¡Disfruta analizando emociones! 😊
