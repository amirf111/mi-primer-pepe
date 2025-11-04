#!/usr/bin/env python3
"""
Beamer to Manim - Generador de videos con Manim desde presentaciones LaTeX Beamer

Uso:
    python beamer_to_manim.py presentacion.tex [opciones]

Opciones:
    -o, --output     Nombre del archivo de salida (default: scenes.py)
    -r, --render     Renderizar automáticamente con Manim
    -q, --quality    Calidad del video: l(ow), m(edium), h(igh), k(4k) (default: m)
    -p, --preview    Mostrar preview después de renderizar
    --fps            Frames por segundo (default: 30)
"""

import argparse
import os
import sys
import subprocess
from pathlib import Path

from beamer_parser import BeamerParser
from manim_generator import generate_scene_file


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(
        description='Genera videos con Manim a partir de presentaciones LaTeX Beamer',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python beamer_to_manim.py presentacion.tex
  python beamer_to_manim.py presentacion.tex -o mis_escenas.py -r -q h
  python beamer_to_manim.py presentacion.tex --render --preview --quality high

Calidades disponibles:
  l, low      - 480p, 15fps (rápido para pruebas)
  m, medium   - 720p, 30fps (default, buena calidad)
  h, high     - 1080p, 60fps (alta calidad)
  k, 4k       - 2160p, 60fps (máxima calidad)
        """
    )

    parser.add_argument(
        'input_file',
        type=str,
        help='Archivo LaTeX Beamer de entrada (.tex)'
    )

    parser.add_argument(
        '-o', '--output',
        type=str,
        default='scenes.py',
        help='Archivo Python de salida con las escenas (default: scenes.py)'
    )

    parser.add_argument(
        '-r', '--render',
        action='store_true',
        help='Renderizar automáticamente con Manim después de generar las escenas'
    )

    parser.add_argument(
        '-q', '--quality',
        type=str,
        choices=['l', 'low', 'm', 'medium', 'h', 'high', 'k', '4k'],
        default='m',
        help='Calidad del video renderizado (default: medium)'
    )

    parser.add_argument(
        '-p', '--preview',
        action='store_true',
        help='Mostrar preview del video después de renderizar'
    )

    parser.add_argument(
        '--fps',
        type=int,
        default=30,
        help='Frames por segundo (default: 30)'
    )

    parser.add_argument(
        '--scene',
        type=str,
        default='CompletePresentation',
        help='Nombre de la escena a renderizar (default: CompletePresentation)'
    )

    parser.add_argument(
        '--transparent',
        action='store_true',
        help='Renderizar con fondo transparente'
    )

    args = parser.parse_args()

    # Verificar que el archivo de entrada existe
    if not os.path.exists(args.input_file):
        print(f"Error: El archivo '{args.input_file}' no existe.")
        sys.exit(1)

    # Verificar extensión .tex
    if not args.input_file.endswith('.tex'):
        print("Advertencia: El archivo no tiene extensión .tex")

    print("=" * 70)
    print("BEAMER TO MANIM - Generador de videos desde LaTeX Beamer")
    print("=" * 70)
    print()

    # Paso 1: Parsear el archivo Beamer
    print(f"[1/3] Parseando archivo Beamer: {args.input_file}")
    try:
        beamer_parser = BeamerParser(args.input_file)
        frames = beamer_parser.parse()
        metadata = beamer_parser.get_metadata()
    except Exception as e:
        print(f"Error al parsear el archivo Beamer: {e}")
        sys.exit(1)

    print(f"  ✓ Título: {metadata.get('title', 'Sin título')}")
    print(f"  ✓ Autor: {metadata.get('author', 'Sin autor')}")
    print(f"  ✓ Frames encontrados: {len(frames)}")
    print()

    # Paso 2: Generar archivo de escenas Manim
    print(f"[2/3] Generando escenas Manim: {args.output}")
    try:
        generate_scene_file(frames, metadata, args.output)
        print(f"  ✓ Archivo generado exitosamente")
    except Exception as e:
        print(f"Error al generar las escenas: {e}")
        sys.exit(1)
    print()

    # Paso 3: Renderizar con Manim (opcional)
    if args.render:
        print(f"[3/3] Renderizando con Manim...")

        # Mapear calidad a flags de Manim
        quality_map = {
            'l': '-ql',
            'low': '-ql',
            'm': '-qm',
            'medium': '-qm',
            'h': '-qh',
            'high': '-qh',
            'k': '-qk',
            '4k': '-qk'
        }

        quality_flag = quality_map.get(args.quality, '-qm')

        # Construir comando de Manim
        manim_cmd = ['manim', quality_flag]

        if args.preview:
            manim_cmd.append('-p')

        if args.transparent:
            manim_cmd.append('--transparent')

        manim_cmd.extend([
            '--fps', str(args.fps),
            args.output,
            args.scene
        ])

        print(f"  Comando: {' '.join(manim_cmd)}")
        print()

        try:
            # Ejecutar Manim
            result = subprocess.run(manim_cmd, check=True)

            if result.returncode == 0:
                print()
                print("  ✓ Video renderizado exitosamente")

                # Buscar el archivo de video generado
                video_dir = Path('media') / 'videos' / Path(args.output).stem / quality_flag.replace('-q', '')
                if video_dir.exists():
                    videos = list(video_dir.glob('*.mp4'))
                    if videos:
                        print(f"  ✓ Video guardado en: {videos[0]}")

        except subprocess.CalledProcessError as e:
            print(f"Error al renderizar con Manim: {e}")
            sys.exit(1)
        except FileNotFoundError:
            print("Error: Manim no está instalado o no está en el PATH")
            print("Instala Manim con: pip install manim")
            sys.exit(1)
    else:
        print(f"[3/3] Para renderizar el video, ejecuta:")
        print(f"      manim -pqm {args.output} {args.scene}")

    print()
    print("=" * 70)
    print("¡Proceso completado!")
    print("=" * 70)


if __name__ == "__main__":
    main()
