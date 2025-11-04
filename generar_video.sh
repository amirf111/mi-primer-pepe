#!/bin/bash
# Script de ejemplo para generar video desde presentación Beamer

# Verificar que se proporcionó un archivo
if [ $# -eq 0 ]; then
    echo "Uso: ./generar_video.sh archivo.tex [calidad]"
    echo ""
    echo "Calidades: low, medium (default), high, 4k"
    echo ""
    echo "Ejemplo: ./generar_video.sh ejemplo.tex high"
    exit 1
fi

ARCHIVO=$1
CALIDAD=${2:-medium}

echo "===================================="
echo "Generando video con Manim"
echo "===================================="
echo "Archivo: $ARCHIVO"
echo "Calidad: $CALIDAD"
echo ""

# Generar y renderizar
python beamer_to_manim.py "$ARCHIVO" -r -p -q "$CALIDAD"

echo ""
echo "¡Listo!"
