# 🚀 GUÍA DE INSTALACIÓN RÁPIDA

## Windows 10/11

### Opción 1: Línea de Comandos (CMD/PowerShell)

1. **Abre CMD o PowerShell** (tecla Windows + R, escribe `cmd`)

2. **Navega a la carpeta del proyecto:**
   ```cmd
   cd C:\ruta\a\tu\proyecto
   ```

3. **Crea entorno virtual:**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

4. **Instala dependencias:**
   ```cmd
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. **Ejecuta la aplicación:**
   ```cmd
   python emotion_detector.py
   ```

### Opción 2: Visual Studio Code (Recomendado)

1. Abre VS Code
2. File → Open Folder → Selecciona la carpeta del proyecto
3. Abre Terminal (Ctrl + `)
4. Copia y pega los comandos del paso 3-5 anterior

---

## macOS

### Usando Terminal

1. **Abre Terminal** (Command + Espacio, escribe `terminal`)

2. **Navega a la carpeta:**
   ```bash
   cd /ruta/a/tu/proyecto
   ```

3. **Verifica Python:**
   ```bash
   python3 --version
   # Debería ser 3.8 o superior
   ```

4. **Crea entorno virtual:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. **Instala dependencias:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. **Ejecuta:**
   ```bash
   python emotion_detector.py
   ```

> **Nota:** Si tienes M1/M2 Mac, posiblemente necesites:
> ```bash
> pip install tensorflow-macos
> ```

---

## Linux (Ubuntu/Debian)

### Terminal

1. **Abre Terminal** (Ctrl + Alt + T)

2. **Instala Python y dependencias del sistema:**
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-venv
   sudo apt install python3-tk  # Para Tkinter
   ```

3. **Navega a la carpeta:**
   ```bash
   cd /ruta/a/tu/proyecto
   ```

4. **Crea entorno virtual:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. **Instala dependencias:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. **Ejecuta:**
   ```bash
   python emotion_detector.py
   ```

---

## ⚡ Verificar Instalación

Después de instalar, ejecuta el verificador:

**Windows:**
```cmd
python verificar_instalacion.py
```

**macOS/Linux:**
```bash
python3 verificar_instalacion.py
```

Debería mostrar todo en verde (✓).

---

## 🆘 Problemas Comunes

### "Python no reconocido"

**Windows:**
- Reinstala Python marcando "Add Python to PATH"

**macOS/Linux:**
- Usa `python3` en lugar de `python`

### "pip: command not found"

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### "No permission denied"

**Linux/macOS:**
```bash
pip install --user -r requirements.txt
```

### Lentitud en primera ejecución

Es normal - está descargando modelos (~200 MB). Paciencia 😊

---

## 💻 Si prefieres un IDE

### PyCharm Community (Gratis)

1. Descarga desde [jetbrains.com](https://www.jetbrains.com/pycharm/)
2. Abre el proyecto
3. File → Settings → Project → Python Interpreter
4. Configura el venv
5. Run → Run emotion_detector.py

### Visual Studio Code (Gratis)

1. Descarga desde [code.visualstudio.com](https://code.visualstudio.com/)
2. Instala extensión "Python"
3. Abre el proyecto
4. Usa la terminal integrada (Ctrl + `)

---

## 📊 Sistema recomendado

- **CPU:** Intel Core i5 o superior
- **RAM:** 8 GB mínimo (4 GB funciona)
- **Almacenamiento:** 2 GB libres
- **Conexión:** Internet para primera descarga

¡Listo! Ya puedes usar la aplicación. 🎉
