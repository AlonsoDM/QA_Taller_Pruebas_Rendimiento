# ============================================
# Taller de Código: Algoritmo Genético + Gymnasium
# Script de instalación y ejecución automatizada
# Autores: Pablo Mesén y Alonso Durán
# ============================================

Write-Host "Iniciando instalación y ejecución del taller de rendimiento..." -ForegroundColor Cyan

# 1. Crear entorno virtual (carpeta: venv_cartpole)
if (!(Test-Path -Path "venv_cartpole")) {
    Write-Host "Creando entorno virtual 'venv_cartpole'..."
    python -m venv venv
} else {
    Write-Host "El entorno virtual ya existe. Continuando..."
}

# 2. Activar entorno virtual
Write-Host "Activando entorno virtual..."
& venv\Scripts\Activate.ps1

# 3. Actualizar pip y setuptools
Write-Host "Actualizando pip y setuptools..."
python -m pip install --upgrade pip setuptools wheel

# 4. Instalar gymnasium con classic_control
Write-Host "Instalando Gymnasium con classic_control..."
python -m pip install "gymnasium[classic_control]"

# 5. Instalar dependencias desde requirements.txt
if (Test-Path "requirements.txt") {
    Write-Host "Instalando dependencias desde requirements.txt..."
    python -m pip install -r requirements.txt
} else {
    Write-Host "No se encontró 'requirements.txt'. Instalando dependencias básicas..."
    python -m pip install pytest pytest-benchmark numpy
}

# 6. Ejecutar script principal (genetic_agent.py)
Write-Host "Ejecutando el algoritmo genético con Gymnasium..."
python .\genetic_agent.py

# 7. (Opcional) Ejecutar benchmark de rendimiento
Write-Host "Ejecutando pruebas de benchmark (pytest-benchmark)..."
pytest -q --benchmark-only

# 8. (Opcional) Ejecutar análisis de profiling
Write-Host "Ejecutando análisis de rendimiento detallado"
python .\profile_analysis.py

Write-Host "Taller completado exitosamente." -ForegroundColor Green
Write-Host "Revisa los resultados del benchmark y profiling en la carpeta del proyecto." -ForegroundColor Yellow