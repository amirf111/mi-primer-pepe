"""
Generador de escenas Manim a partir de frames Beamer
"""

from manim import *
from beamer_parser import BeamerFrame
from typing import List


class BeamerSlide(Scene):
    """Escena base para un slide de Beamer"""

    def __init__(self, frame: BeamerFrame, slide_number: int, total_slides: int, **kwargs):
        super().__init__(**kwargs)
        self.frame = frame
        self.slide_number = slide_number
        self.total_slides = total_slides

    def construct(self):
        """Construye la animación del slide"""
        # Configuración de colores y estilos
        title_color = BLUE
        text_color = WHITE
        bullet_color = YELLOW

        # Título del slide
        if self.frame.title:
            title = Text(self.frame.title, font_size=48, color=title_color)
            title.to_edge(UP, buff=0.5)
            self.play(Write(title), run_time=1)
            self.wait(0.5)

            # Línea debajo del título
            line = Line(
                start=title.get_corner(DL) + DOWN * 0.1,
                end=title.get_corner(DR) + DOWN * 0.1,
                color=title_color
            )
            self.play(Create(line), run_time=0.5)

        # Contenido del slide
        content_group = VGroup()
        y_offset = 2 if self.frame.title else 3

        # Mostrar items de listas
        if self.frame.items:
            for i, item in enumerate(self.frame.items[:6]):  # Máximo 6 items
                bullet = Text("•", font_size=36, color=bullet_color)
                item_text = Text(item, font_size=32, color=text_color)

                # Limitar longitud del texto
                if len(item) > 60:
                    item_text = Text(item[:57] + "...", font_size=32, color=text_color)

                item_text.next_to(bullet, RIGHT, buff=0.2)
                item_group = VGroup(bullet, item_text)
                item_group.move_to(UP * (y_offset - i * 0.8) + LEFT * 2)
                item_group.align_to(LEFT * 5, LEFT)

                content_group.add(item_group)
                self.play(FadeIn(item_group, shift=RIGHT * 0.5), run_time=0.5)
                self.wait(0.3)

        # Mostrar ecuaciones
        elif self.frame.equations:
            for i, equation in enumerate(self.frame.equations[:3]):  # Máximo 3 ecuaciones
                try:
                    eq = MathTex(equation, font_size=44, color=text_color)
                    eq.move_to(UP * (y_offset - i * 1.5))
                    content_group.add(eq)
                    self.play(Write(eq), run_time=1.5)
                    self.wait(0.5)
                except Exception as e:
                    # Si hay error al parsear LaTeX, mostrar como texto
                    eq_text = Text(f"${equation}$", font_size=36, color=text_color)
                    eq_text.move_to(UP * (y_offset - i * 1.5))
                    content_group.add(eq_text)
                    self.play(FadeIn(eq_text), run_time=1)

        # Mostrar contenido de texto
        elif self.frame.content:
            for i, paragraph in enumerate(self.frame.content[:3]):  # Máximo 3 párrafos
                # Limitar longitud del párrafo
                if len(paragraph) > 200:
                    paragraph = paragraph[:197] + "..."

                para_text = Text(paragraph, font_size=28, color=text_color)
                para_text.move_to(UP * (y_offset - i * 1.2))
                para_text.set_width(min(para_text.width, 12))

                content_group.add(para_text)
                self.play(FadeIn(para_text), run_time=0.8)
                self.wait(0.4)

        # Número de slide (footer)
        slide_info = Text(
            f"{self.slide_number}/{self.total_slides}",
            font_size=20,
            color=GRAY
        )
        slide_info.to_corner(DR, buff=0.3)
        self.play(FadeIn(slide_info), run_time=0.3)

        # Pausa final en el slide
        self.wait(2)


class TitleSlide(Scene):
    """Escena para el slide de título"""

    def __init__(self, title: str, author: str, date: str, **kwargs):
        super().__init__(**kwargs)
        self.title_text = title
        self.author_text = author
        self.date_text = date

    def construct(self):
        """Construye la animación del slide de título"""
        # Título principal
        title = Text(self.title_text, font_size=56, color=BLUE)
        title.move_to(UP * 1.5)

        # Autor
        author = Text(self.author_text, font_size=36, color=WHITE)
        author.move_to(ORIGIN)

        # Fecha
        date = Text(self.date_text, font_size=28, color=GRAY)
        date.move_to(DOWN * 1.5)

        # Animaciones
        self.play(Write(title), run_time=1.5)
        self.wait(0.5)
        self.play(FadeIn(author, shift=UP * 0.5), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(date, shift=UP * 0.5), run_time=1)
        self.wait(2)


class BeamerPresentation(Scene):
    """Escena completa de la presentación"""

    def __init__(self, frames: List[BeamerFrame], metadata: dict, **kwargs):
        super().__init__(**kwargs)
        self.frames = frames
        self.metadata = metadata

    def construct(self):
        """Construye toda la presentación"""
        # Slide de título
        if self.metadata.get('title'):
            title_scene = TitleSlide(
                self.metadata.get('title', 'Presentación'),
                self.metadata.get('author', ''),
                self.metadata.get('date', '')
            )
            title_scene.construct()

        # Slides de contenido
        for i, frame in enumerate(self.frames, 1):
            slide = BeamerSlide(frame, i, len(self.frames))
            slide.construct()

            # Transición entre slides (opcional)
            if i < len(self.frames):
                self.clear()


def generate_scene_file(frames: List[BeamerFrame], metadata: dict, output_file: str):
    """
    Genera un archivo Python con todas las escenas
    para poder renderizar con Manim desde línea de comandos
    """

    scene_code = f'''"""
Escenas generadas automáticamente desde presentación Beamer
"""

from manim import *
from manim_generator import BeamerSlide, TitleSlide
from beamer_parser import BeamerFrame

# Metadatos
TITLE = "{metadata.get('title', 'Presentación')}"
AUTHOR = "{metadata.get('author', '')}"
DATE = "{metadata.get('date', '')}"

class TitleScene(Scene):
    """Slide de título"""
    def construct(self):
        title_slide = TitleSlide(TITLE, AUTHOR, DATE)
        title_slide.construct()

'''

    # Generar una clase por cada frame
    for i, frame in enumerate(frames, 1):
        # Escapar comillas en el contenido
        title = frame.title.replace('"', '\\"').replace("'", "\\'")
        items = [item.replace('"', '\\"').replace("'", "\\'") for item in frame.items]
        equations = [eq.replace('"', '\\"').replace("'", "\\'") for eq in frame.equations]
        content = [c.replace('"', '\\"').replace("'", "\\'") for c in frame.content]

        scene_code += f'''
class Slide{i}(Scene):
    """Slide {i}: {title}"""
    def construct(self):
        frame = BeamerFrame(
            title="{title}",
            items={items},
            equations={equations},
            content={content}
        )
        slide = BeamerSlide(frame, {i}, {len(frames)})
        slide.construct()

'''

    # Escena completa
    scene_code += f'''
class CompletePresentation(Scene):
    """Presentación completa"""
    def construct(self):
        # Título
        title_scene = TitleSlide(TITLE, AUTHOR, DATE)
        title_scene.construct()

        # Todos los slides
'''

    for i in range(1, len(frames) + 1):
        scene_code += f'''        slide{i} = Slide{i}()
        slide{i}.construct()
        self.clear()

'''

    # Escribir archivo
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(scene_code)

    print(f"Archivo de escenas generado: {output_file}")
    print(f"Para renderizar: manim -pql {output_file} CompletePresentation")
