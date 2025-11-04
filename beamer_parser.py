"""
Parser para presentaciones LaTeX Beamer
Extrae frames y su contenido para generar videos con Manim
"""

import re
from typing import List, Dict, Any
from dataclasses import dataclass, field


@dataclass
class BeamerFrame:
    """Representa un frame (slide) de una presentación Beamer"""
    title: str = ""
    content: List[str] = field(default_factory=list)
    items: List[str] = field(default_factory=list)
    equations: List[str] = field(default_factory=list)
    frame_options: str = ""
    raw_content: str = ""


class BeamerParser:
    """Parser para archivos LaTeX Beamer"""

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.content = ""
        self.frames: List[BeamerFrame] = []
        self.title = ""
        self.author = ""
        self.date = ""

    def parse(self) -> List[BeamerFrame]:
        """Parse el archivo Beamer y extrae todos los frames"""
        with open(self.filepath, 'r', encoding='utf-8') as f:
            self.content = f.read()

        # Extraer metadatos
        self._extract_metadata()

        # Extraer frames
        self._extract_frames()

        return self.frames

    def _extract_metadata(self):
        """Extrae título, autor y fecha de la presentación"""
        title_match = re.search(r'\\title\{([^}]+)\}', self.content)
        if title_match:
            self.title = title_match.group(1)

        author_match = re.search(r'\\author\{([^}]+)\}', self.content)
        if author_match:
            self.author = author_match.group(1)

        date_match = re.search(r'\\date\{([^}]+)\}', self.content)
        if date_match:
            self.date = date_match.group(1)

    def _extract_frames(self):
        """Extrae todos los frames del documento"""
        # Patrón para encontrar frames
        frame_pattern = r'\\begin\{frame\}(?:\[([^\]]*)\])?\s*(?:\{([^}]*)\})?(.*?)\\end\{frame\}'

        frames = re.finditer(frame_pattern, self.content, re.DOTALL)

        for match in frames:
            frame_options = match.group(1) or ""
            frame_title = match.group(2) or ""
            frame_content = match.group(3) or ""

            # Crear objeto BeamerFrame
            frame = BeamerFrame(
                title=self._clean_latex(frame_title),
                frame_options=frame_options,
                raw_content=frame_content
            )

            # Extraer título si está dentro del frame con \frametitle
            if not frame.title:
                frametitle_match = re.search(r'\\frametitle\{([^}]+)\}', frame_content)
                if frametitle_match:
                    frame.title = self._clean_latex(frametitle_match.group(1))

            # Extraer items de listas
            frame.items = self._extract_items(frame_content)

            # Extraer ecuaciones
            frame.equations = self._extract_equations(frame_content)

            # Extraer contenido general (texto sin comandos LaTeX)
            frame.content = self._extract_text_content(frame_content)

            self.frames.append(frame)

    def _extract_items(self, content: str) -> List[str]:
        """Extrae items de listas itemize o enumerate"""
        items = []

        # Buscar bloques itemize o enumerate
        list_pattern = r'\\begin\{(?:itemize|enumerate)\}(.*?)\\end\{(?:itemize|enumerate)\}'
        lists = re.finditer(list_pattern, content, re.DOTALL)

        for list_match in lists:
            list_content = list_match.group(1)
            # Extraer cada item
            item_pattern = r'\\item\s+([^\n\\]+(?:\\[^i][^\n]*)?)'
            items_in_list = re.findall(item_pattern, list_content)
            items.extend([self._clean_latex(item.strip()) for item in items_in_list])

        return items

    def _extract_equations(self, content: str) -> List[str]:
        """Extrae ecuaciones matemáticas"""
        equations = []

        # Ecuaciones en entorno equation
        eq_pattern = r'\\begin\{equation\*?\}(.*?)\\end\{equation\*?\}'
        eqs = re.findall(eq_pattern, content, re.DOTALL)
        equations.extend([eq.strip() for eq in eqs])

        # Ecuaciones inline con $$
        inline_eqs = re.findall(r'\$\$([^\$]+)\$\$', content)
        equations.extend([eq.strip() for eq in inline_eqs])

        # Ecuaciones con \[ \]
        bracket_eqs = re.findall(r'\\\[(.*?)\\\]', content, re.DOTALL)
        equations.extend([eq.strip() for eq in bracket_eqs])

        return equations

    def _extract_text_content(self, content: str) -> List[str]:
        """Extrae párrafos de texto limpio"""
        # Remover entornos de listas
        content = re.sub(r'\\begin\{(?:itemize|enumerate)\}.*?\\end\{(?:itemize|enumerate)\}', '', content, flags=re.DOTALL)

        # Remover ecuaciones
        content = re.sub(r'\\begin\{equation\*?\}.*?\\end\{equation\*?\}', '', content, flags=re.DOTALL)
        content = re.sub(r'\$\$.*?\$\$', '', content)
        content = re.sub(r'\\\[.*?\\\]', '', content, flags=re.DOTALL)

        # Remover comandos comunes
        content = re.sub(r'\\frametitle\{[^}]+\}', '', content)
        content = re.sub(r'\\framesubtitle\{[^}]+\}', '', content)

        # Limpiar LaTeX
        content = self._clean_latex(content)

        # Dividir en párrafos
        paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]

        return paragraphs

    def _clean_latex(self, text: str) -> str:
        """Limpia comandos LaTeX básicos del texto"""
        # Remover comentarios
        text = re.sub(r'%.*$', '', text, flags=re.MULTILINE)

        # Comandos de formato simples
        text = re.sub(r'\\textbf\{([^}]+)\}', r'\1', text)
        text = re.sub(r'\\textit\{([^}]+)\}', r'\1', text)
        text = re.sub(r'\\emph\{([^}]+)\}', r'\1', text)
        text = re.sub(r'\\underline\{([^}]+)\}', r'\1', text)

        # Eliminar comandos vacíos
        text = re.sub(r'\\[a-zA-Z]+\s*', ' ', text)

        # Limpiar espacios múltiples
        text = re.sub(r'\s+', ' ', text)

        return text.strip()

    def get_metadata(self) -> Dict[str, str]:
        """Retorna los metadatos de la presentación"""
        return {
            'title': self.title,
            'author': self.author,
            'date': self.date
        }


def main():
    """Función de ejemplo para probar el parser"""
    import sys

    if len(sys.argv) < 2:
        print("Uso: python beamer_parser.py <archivo.tex>")
        sys.exit(1)

    parser = BeamerParser(sys.argv[1])
    frames = parser.parse()

    print(f"Presentación: {parser.title}")
    print(f"Autor: {parser.author}")
    print(f"Fecha: {parser.date}")
    print(f"\nTotal de frames: {len(frames)}\n")

    for i, frame in enumerate(frames, 1):
        print(f"--- Frame {i} ---")
        print(f"Título: {frame.title}")
        if frame.items:
            print(f"Items: {len(frame.items)}")
            for item in frame.items:
                print(f"  - {item}")
        if frame.equations:
            print(f"Ecuaciones: {len(frame.equations)}")
        if frame.content:
            print(f"Contenido: {len(frame.content)} párrafos")
        print()


if __name__ == "__main__":
    main()
