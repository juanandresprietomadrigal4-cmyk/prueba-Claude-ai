"""
APLICACIÓN DE DETECCIÓN DE EMOCIONES FACIALES

Herramienta para analizar expresiones faciales en imágenes estáticas.

Autor: IA Assistant
Versión: 1.0
Descripción: Aplicación de escritorio que utiliza DeepFace para detectar
y clasificar emociones en rostros. Interfaz intuitiva con visualización
de resultados detallados.
"""

import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
from PIL import Image, ImageTk, ImageDraw
import cv2
import numpy as np
from deepface import DeepFace
import threading
from pathlib import Path
import os


class EmotionDetectionApp:
    """
    Clase principal para la aplicación de detección de emociones.
    
    Gestiona:
    - Interfaz gráfica con Tkinter
    - Carga de imágenes
    - Procesamiento con DeepFace
    - Visualización de resultados
    """
    
    # Diccionario de emociones en español
    EMOTION_TRANSLATION = {
        'angry': 'Enojado',
        'disgust': 'Disgustado',
        'fear': 'Asustado',
        'happy': 'Feliz',
        'neutral': 'Neutral',
        'sad': 'Triste',
        'surprise': 'Sorprendido'
    }
    
    # Colores para cada emoción (RGB)
    EMOTION_COLORS = {
        'angry': '#FF4444',
        'disgust': '#9B59B6',
        'fear': '#3498DB',
        'happy': '#F1C40F',
        'neutral': '#95A5A6',
        'sad': '#2980B9',
        'surprise': '#E74C3C'
    }
    
    def __init__(self, root):
        """
        Inicializa la aplicación.
        
        Args:
            root: Ventana raíz de Tkinter
        """
        self.root = root
        self.root.title("Detector de Emociones Faciales")
        self.root.geometry("1000x700")
        self.root.configure(bg="#0F1419")
        
        # Variables de estado
        self.image_path = None
        self.current_image = None
        self.processed_image = None
        self.emotion_results = None
        self.is_processing = False
        
        # Configurar estilo
        self._setup_styles()
        
        # Construir interfaz
        self._build_ui()
        
    def _setup_styles(self):
        """Configura los estilos y temas de la aplicación."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colores base
        bg_primary = "#0F1419"
        bg_secondary = "#1A1F26"
        accent_color = "#00D9FF"
        text_primary = "#FFFFFF"
        
        # Configurar tema
        style.configure('TButton', font=('Segoe UI', 10, 'bold'))
        style.configure('TLabel', background=bg_primary, foreground=text_primary)
        style.configure('TFrame', background=bg_primary)
        
    def _build_ui(self):
        """Construye la interfaz gráfica de usuario."""
        
        # Frame principal con dos columnas
        main_container = tk.Frame(self.root, bg="#0F1419")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # ========== COLUMNA IZQUIERDA: CONTROLES ==========
        left_panel = tk.Frame(main_container, bg="#0F1419")
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 20))
        
        # Título
        title_label = tk.Label(
            left_panel,
            text="ANÁLISIS DE\nEMOCIONES",
            font=('Segoe UI', 24, 'bold'),
            fg="#00D9FF",
            bg="#0F1419",
            justify=tk.LEFT
        )
        title_label.pack(pady=(0, 20))
        
        # Descripción
        desc_label = tk.Label(
            left_panel,
            text="Carga una foto y descubre\nlas emociones detectadas",
            font=('Segoe UI', 10),
            fg="#A0A0A0",
            bg="#0F1419",
            justify=tk.LEFT
        )
        desc_label.pack(pady=(0, 30))
        
        # Botón Cargar Imagen
        load_btn = tk.Button(
            left_panel,
            text="📁  CARGAR IMAGEN",
            command=self._load_image,
            bg="#00D9FF",
            fg="#000000",
            font=('Segoe UI', 11, 'bold'),
            padx=15,
            pady=12,
            border=0,
            cursor="hand2",
            activebackground="#00B8CC",
            activeforeground="#000000"
        )
        load_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Botón Analizar
        analyze_btn = tk.Button(
            left_panel,
            text="🔍  ANALIZAR",
            command=self._analyze_image,
            bg="#FF6B6B",
            fg="#FFFFFF",
            font=('Segoe UI', 11, 'bold'),
            padx=15,
            pady=12,
            border=0,
            cursor="hand2",
            activebackground="#E55555",
            activeforeground="#FFFFFF"
        )
        analyze_btn.pack(fill=tk.X, pady=(0, 30))
        
        # Separador
        sep = tk.Frame(left_panel, bg="#2A2F37", height=1)
        sep.pack(fill=tk.X, pady=20)
        
        # Sección de Resultados
        results_label = tk.Label(
            left_panel,
            text="RESULTADOS",
            font=('Segoe UI', 12, 'bold'),
            fg="#00D9FF",
            bg="#0F1419"
        )
        results_label.pack(pady=(0, 15))
        
        # Panel de scroll para resultados
        self.results_frame = tk.Frame(left_panel, bg="#1A1F26")
        self.results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Mensaje inicial
        self.status_label = tk.Label(
            self.results_frame,
            text="Carga una imagen para\ncomenzar el análisis",
            font=('Segoe UI', 10),
            fg="#808080",
            bg="#1A1F26",
            justify=tk.CENTER,
            padx=10,
            pady=20
        )
        self.status_label.pack(fill=tk.BOTH, expand=True)
        
        # ========== COLUMNA DERECHA: VISUALIZACIÓN ==========
        right_panel = tk.Frame(main_container, bg="#0F1419")
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Canvas para imagen
        self.image_canvas = tk.Canvas(
            right_panel,
            bg="#1A1F26",
            highlightthickness=2,
            highlightbackground="#2A2F37",
            cursor="crosshair"
        )
        self.image_canvas.pack(fill=tk.BOTH, expand=True)
        
        # Mostrar imagen de bienvenida
        self._show_welcome_message()
        
    def _show_welcome_message(self):
        """Muestra un mensaje de bienvenida en el canvas."""
        self.image_canvas.delete("all")
        width = self.image_canvas.winfo_width()
        height = self.image_canvas.winfo_height()
        
        if width <= 1 or height <= 1:
            self.root.after(100, self._show_welcome_message)
            return
        
        # Dibujar mensaje de bienvenida
        self.image_canvas.create_text(
            width // 2,
            height // 2,
            text="👁️\n\nCarga una imagen\npara comenzar",
            font=('Segoe UI', 20, 'bold'),
            fill="#2A2F37",
            justify=tk.CENTER
        )
        
    def _load_image(self):
        """Abre diálogo para seleccionar una imagen."""
        file_path = filedialog.askopenfilename(
            title="Seleccionar imagen",
            filetypes=[
                ("Archivos de imagen", "*.jpg *.jpeg *.png *.bmp *.tiff"),
                ("JPG", "*.jpg *.jpeg"),
                ("PNG", "*.png"),
                ("Todos", "*.*")
            ]
        )
        
        if file_path:
            self.image_path = file_path
            self._display_image(file_path)
            self.status_label.config(
                text="✓ Imagen cargada\n\nHaz clic en ANALIZAR\npara detectar emociones",
                fg="#00D9FF"
            )
            
    def _display_image(self, path):
        """
        Muestra la imagen en el canvas.
        
        Args:
            path: Ruta de la imagen
        """
        try:
            # Cargar imagen
            img = Image.open(path)
            
            # Obtener dimensiones del canvas
            canvas_width = self.image_canvas.winfo_width()
            canvas_height = self.image_canvas.winfo_height()
            
            if canvas_width <= 1 or canvas_height <= 1:
                canvas_width = 600
                canvas_height = 500
            
            # Redimensionar imagen manteniendo proporción
            img.thumbnail((canvas_width - 20, canvas_height - 20), Image.Resampling.LANCZOS)
            
            # Convertir a PhotoImage
            photo = ImageTk.PhotoImage(img)
            
            # Mostrar en canvas
            self.image_canvas.delete("all")
            self.image_canvas.create_image(
                canvas_width // 2,
                canvas_height // 2,
                image=photo
            )
            self.image_canvas.image = photo
            self.current_image = img
            self.processed_image = None
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la imagen: {str(e)}")
            
    def _analyze_image(self):
        """Inicia el análisis de la imagen en un hilo separado."""
        if not self.image_path:
            messagebox.showwarning(
                "Advertencia",
                "Por favor, carga una imagen primero"
            )
            return
        
        # Iniciar análisis en hilo separado para no bloquear UI
        self.is_processing = True
        self.status_label.config(text="⏳ Analizando...", fg="#FFA500")
        
        thread = threading.Thread(target=self._process_image)
        thread.daemon = True
        thread.start()
    
    def _process_image(self):
        """Realiza el análisis con DeepFace en segundo plano."""
        try:
            img = cv2.imread(self.image_path)
            if img is None:
                raise Exception("No se pudo leer el archivo de imagen")

            # ELIMINA el argumento 'silent' de aquí:
            results = DeepFace.analyze(
                img_path=img, 
                actions=['emotion'],
                enforce_detection=False
            )

            self._process_results(img, results)

        except Exception as e:
            self.root.after(0, lambda: self._show_error(str(e)))
        finally:
            self.is_processing = False
        
    def _process_results(self, img, results):
        """
        Procesa y visualiza los resultados del análisis.
        
        Args:
            img: Imagen en formato OpenCV
            results: Resultados de DeepFace
        """
        try:
            # 1. Verificar si hay resultados
            if not results or len(results) == 0:
                self.root.after(0, self._show_no_face_detected)
                return
            
            # 2. Extraer información del primer rostro
            face_info = results[0] if isinstance(results, list) else results
            
            # 3. Dibujar el recuadro (Bounding Box)
            img_with_box = img.copy()
            region = face_info['region']
            x, y, w, h = region['x'], region['y'], region['w'], region['h']
            
            # Dibujamos el rectángulo en color Cyan (BGR: 255, 255, 0)
            cv2.rectangle(img_with_box, (x, y), (x + w, y + h), (255, 255, 0), 3)
            
            # 4. Convertir para mostrar en la interfaz
            img_rgb = cv2.cvtColor(img_with_box, cv2.COLOR_BGR2RGB)
            pil_img = Image.fromarray(img_rgb)
            
            self.processed_image = pil_img
            self.emotion_results = face_info['emotion']
            
            # 5. Actualizar la interfaz
            self.root.after(0, self._update_ui_with_results)
            
        except Exception as e:
            error_msg = str(e)
            self.root.after(0, lambda: self._show_error(error_msg))
            
    def _update_ui_with_results(self):
        """Actualiza la interfaz con los resultados del análisis."""
        try:
            # Mostrar imagen procesada
            self._display_processed_image()
            
            # Limpiar panel de resultados
            for widget in self.results_frame.winfo_children():
                widget.destroy()
            
            # Encontrar emoción dominante
            dominant_emotion = max(self.emotion_results, key=self.emotion_results.get)
            dominant_confidence = self.emotion_results[dominant_emotion]
            
            # Mostrar emoción detectada
            emotion_title = tk.Label(
                self.results_frame,
                text=f"😊 {self.EMOTION_TRANSLATION[dominant_emotion]}",
                font=('Segoe UI', 16, 'bold'),
                fg=self.EMOTION_COLORS[dominant_emotion],
                bg="#1A1F26"
            )
            emotion_title.pack(pady=(10, 5))
            
            confidence_label = tk.Label(
                self.results_frame,
                text=f"{dominant_confidence:.1f}% confianza",
                font=('Segoe UI', 10),
                fg="#A0A0A0",
                bg="#1A1F26"
            )
            confidence_label.pack(pady=(0, 15))
            
            # Separador
            sep = tk.Frame(self.results_frame, bg="#2A2F37", height=1)
            sep.pack(fill=tk.X, pady=10)
            
            # Mostrar todas las emociones
            subtitle = tk.Label(
                self.results_frame,
                text="TODAS LAS EMOCIONES",
                font=('Segoe UI', 9, 'bold'),
                fg="#00D9FF",
                bg="#1A1F26"
            )
            subtitle.pack(pady=(10, 10))
            
            # Crear frame con scroll para emociones
            emotions_container = tk.Frame(self.results_frame, bg="#1A1F26")
            emotions_container.pack(fill=tk.BOTH, expand=True, padx=5)
            
            # Ordenar emociones por confianza
            sorted_emotions = sorted(
                self.emotion_results.items(),
                key=lambda x: x[1],
                reverse=True
            )
            
            for emotion, confidence in sorted_emotions:
                self._create_emotion_bar(emotions_container, emotion, confidence)
            
        except Exception as e:
            self._show_error(str(e))
            
    def _create_emotion_bar(self, parent, emotion, confidence):
        """
        Crea una barra de emoción con su porcentaje.
        
        Args:
            parent: Frame padre
            emotion: Nombre de la emoción
            confidence: Porcentaje de confianza
        """
        # Frame para la emoción
        emotion_frame = tk.Frame(parent, bg="#1A1F26")
        emotion_frame.pack(fill=tk.X, pady=5)
        
        # Label con nombre
        name_label = tk.Label(
            emotion_frame,
            text=self.EMOTION_TRANSLATION[emotion],
            font=('Segoe UI', 9),
            fg="#FFFFFF",
            bg="#1A1F26",
            width=12,
            anchor="w"
        )
        name_label.pack(side=tk.LEFT, padx=(5, 10))
        
        # Barra de progreso
        bar_frame = tk.Frame(emotion_frame, bg="#2A2F37", height=6)
        bar_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        # Llenar barra
        fill_width = int((confidence / 100) * 150)
        fill_bar = tk.Frame(
            bar_frame,
            bg=self.EMOTION_COLORS[emotion],
            height=6
        )
        fill_bar.place(width=fill_width, height=6)
        
        # Porcentaje
        percent_label = tk.Label(
            emotion_frame,
            text=f"{confidence:.0f}%",
            font=('Segoe UI', 9, 'bold'),
            fg=self.EMOTION_COLORS[emotion],
            bg="#1A1F26",
            width=4,
            anchor="e"
        )
        percent_label.pack(side=tk.LEFT)
        
    def _display_processed_image(self):
        """Muestra la imagen procesada con bounding box."""
        try:
            canvas_width = self.image_canvas.winfo_width()
            canvas_height = self.image_canvas.winfo_height()
            
            img = self.processed_image.copy()
            img.thumbnail((canvas_width - 20, canvas_height - 20), Image.Resampling.LANCZOS)
            
            photo = ImageTk.PhotoImage(img)
            
            self.image_canvas.delete("all")
            self.image_canvas.create_image(
                canvas_width // 2,
                canvas_height // 2,
                image=photo
            )
            self.image_canvas.image = photo
            
        except Exception as e:
            self._show_error(f"Error al mostrar imagen: {str(e)}")
            
    def _show_no_face_detected(self):
        """Muestra mensaje cuando no se detecta rostro."""
        self.status_label.config(
            text="❌ No se detectó\nrostro en la imagen\n\nIntenta con otra foto",
            fg="#FF6B6B"
        )
        messagebox.showwarning(
            "Sin rostro detectado",
            "No se pudo detectar un rostro en la imagen.\nIntenta con otra foto."
        )
        
    def _show_error(self, error_msg):
        """
        Muestra un mensaje de error.
        
        Args:
            error_msg: Mensaje de error
        """
        self.status_label.config(
            text=f"⚠️ Error:\n{error_msg[:50]}",
            fg="#FF6B6B"
        )
        messagebox.showerror("Error", f"Ocurrió un error:\n{error_msg}")


def main():
    """Función principal para iniciar la aplicación."""
    root = tk.Tk()
    app = EmotionDetectionApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
