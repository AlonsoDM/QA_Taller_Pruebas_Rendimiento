#!/bin/bash
# ============================================
# Taller de Código: Algoritmo Genético + Gymnasium
# Script de instalación y ejecución automatizada
# Autores: Pablo Mesén y Alonso Durán
# ============================================

echo "Iniciando instalación y ejecución del taller de rendimiento..."

# 1. Crear entorno virtual (carpeta: venv)
if [ ! -d "venv" ]; then
    echo "Creando entorno virtual 'venv'..."
    python3 -m venv venv
else
    echo "El entorno virtual ya existe. Continuando..."
fi

# 2. Activar entorno virtual
echo "Activando entorno virtual..."
source venv/bin/activate

# 3. Actualizar pip y setuptools
echo "⬆Actualizando pip y setuptools..."
python -m pip install --upgrade pip setuptools wheel

# 4. Instalar gymnasium con classic_control
echo "Instalando Gymnasium con classic_control..."
python -m pip install "gymnasium[classic_control]"

# 5. Instalar dependencias desde requirements.txt
if [ -f "requirements.txt" ]; then
    echo "Instalando dependencias desde requirements.txt..."
    python -m pip install -r requirements.txt
else
    echo "No se encontró 'requirements.txt'. Instalando dependencias básicas..."
    python -m pip install pytest pytest-benchmark numpy
fi

# 6. Ejecutar script principal
echo "Ejecutando el algoritmo genético con Gymnasium..."
python genetic_agent.py

# 7. (Opcional) Ejecutar benchmark
echo "Ejecutando pruebas de benchmark (pytest-benchmark)..."
pytest -q --benchmark-only

# 8. (Opcional) Ejecutar profiling
echo "Ejecutando análisis de rendimiento detallado (cProfile)..."
python profile_analysis.py

echo "Taller completado exitosamente."
echo "Revisa los resultados del benchmark y profiling en la carpeta del proyecto."