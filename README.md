# Beamer to Manim

🎬 Generador automático de videos con Manim a partir de presentaciones LaTeX Beamer

## 📋 Descripción

Este proyecto convierte presentaciones LaTeX en formato Beamer en videos animados utilizando Manim (Mathematical Animation Engine). Es ideal para crear contenido educativo, tutoriales en video o presentaciones animadas a partir de tus slides LaTeX.

## ✨ Características

- ✅ Parsea archivos LaTeX Beamer automáticamente
- ✅ Extrae títulos, listas, ecuaciones y contenido de texto
- ✅ Genera animaciones fluidas con Manim
- ✅ Soporte para ecuaciones matemáticas LaTeX
- ✅ Múltiples niveles de calidad de renderizado
- ✅ Interfaz de línea de comandos fácil de usar
- ✅ Numeración automática de slides
- ✅ Slide de título con metadatos

## 🚀 Instalación

### Requisitos previos

- Python 3.8 o superior
- FFmpeg (para Manim)

### Paso 1: Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/mi-primer-pepe.git
cd mi-primer-pepe
```

### Paso 2: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 3: Instalar FFmpeg (si no está instalado)

**En Ubuntu/Debian:**
```bash
sudo apt-get install ffmpeg
```

**En macOS:**
```bash
brew install ffmpeg
```

**En Windows:**
Descarga desde [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)

## 📖 Uso

### Uso básico

Genera el archivo de escenas Manim sin renderizar:

```bash
python beamer_to_manim.py ejemplo.tex
```

Esto creará un archivo `scenes.py` con todas las escenas generadas.

### Generar y renderizar automáticamente

```bash
python beamer_to_manim.py ejemplo.tex -r -p
```

Opciones:
- `-r, --render`: Renderiza automáticamente con Manim
- `-p, --preview`: Abre el video al terminar

### Especificar calidad

```bash
python beamer_to_manim.py ejemplo.tex -r -q high
```

Calidades disponibles:
- `low` (l): 480p, 15fps - Para pruebas rápidas
- `medium` (m): 720p, 30fps - Calidad estándar (default)
- `high` (h): 1080p, 60fps - Alta calidad
- `4k` (k): 2160p, 60fps - Máxima calidad

### Opciones avanzadas

```bash
python beamer_to_manim.py presentacion.tex \
  -o mis_escenas.py \
  -r \
  -q high \
  -p \
  --fps 60 \
  --transparent
```

Todas las opciones:

```
-o, --output       Nombre del archivo de salida (default: scenes.py)
-r, --render       Renderizar automáticamente
-q, --quality      Calidad: low, medium, high, 4k (default: medium)
-p, --preview      Mostrar preview después de renderizar
--fps              Frames por segundo (default: 30)
--scene            Escena a renderizar (default: CompletePresentation)
--transparent      Fondo transparente
```

## 📂 Estructura del proyecto

```
mi-primer-pepe/
├── beamer_parser.py        # Parser de archivos Beamer
├── manim_generator.py      # Generador de escenas Manim
├── beamer_to_manim.py      # Script principal
├── ejemplo.tex             # Presentación de ejemplo
├── requirements.txt        # Dependencias
└── README.md              # Este archivo
```

## 🎓 Ejemplo de presentación Beamer

El archivo `ejemplo.tex` incluido contiene una presentación de ejemplo sobre Python y Machine Learning. Puedes usarlo para probar el sistema:

```bash
python beamer_to_manim.py ejemplo.tex -r -p -q medium
```

## 🔧 Formato Beamer soportado

### Elementos compatibles

- ✅ Slide de título (`\title`, `\author`, `\date`)
- ✅ Frames con título
- ✅ Listas (`itemize` y `enumerate`)
- ✅ Ecuaciones (`equation`, `\[...\]`, `$$...$$`)
- ✅ Párrafos de texto
- ✅ Comandos de formato básicos (`\textbf`, `\textit`, etc.)

### Ejemplo de frame Beamer

```latex
\begin{frame}{Mi Título}
\begin{itemize}
    \item Primer punto
    \item Segundo punto
    \item Tercer punto
\end{itemize}
\end{frame}
```

### Ecuaciones

```latex
\begin{frame}{Ecuación}
La fórmula cuadrática es:

\begin{equation}
x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
\end{equation}
\end{frame}
```

## 🎨 Personalización

### Modificar colores y estilos

Edita `manim_generator.py` y modifica las constantes de color en la clase `BeamerSlide`:

```python
title_color = BLUE    # Color del título
text_color = WHITE    # Color del texto
bullet_color = YELLOW # Color de los bullets
```

### Ajustar tiempos de animación

En `manim_generator.py`, busca las llamadas a `.play()` y modifica el parámetro `run_time`:

```python
self.play(Write(title), run_time=1)  # Ajusta el tiempo aquí
```

## 📝 Renderizado manual

Si prefieres tener más control sobre el renderizado, genera primero el archivo de escenas:

```bash
python beamer_to_manim.py presentacion.tex -o mis_escenas.py
```

Luego renderiza manualmente con Manim:

```bash
# Renderizar toda la presentación
manim -pqh mis_escenas.py CompletePresentation

# Renderizar solo un slide específico
manim -pqh mis_escenas.py Slide3

# Renderizar con fondo transparente
manim -pqh --transparent mis_escenas.py CompletePresentation
```

## 🐛 Solución de problemas

### Error: "Manim not found"

Asegúrate de tener Manim instalado:
```bash
pip install manim
```

### Error al parsear ecuaciones

Algunas ecuaciones LaTeX complejas pueden no renderizarse correctamente. El sistema mostrará un mensaje de error pero continuará con el resto del contenido.

### Video no se genera

Verifica que FFmpeg esté instalado:
```bash
ffmpeg -version
```

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver archivo `LICENSE` para más detalles.

## 🙏 Agradecimientos

- [Manim Community](https://www.manim.community/) - Por el increíble motor de animación
- [Beamer](https://github.com/josephwright/beamer) - Por el paquete LaTeX de presentaciones

## 📧 Contacto

Si tienes preguntas o sugerencias, abre un issue en el repositorio.

---

⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub!
