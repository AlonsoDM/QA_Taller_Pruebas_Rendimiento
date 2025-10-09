# Taller: Pruebas de Rendimiento con Algoritmos Genéticos y Gymnasium

## Objetivo General

El objetivo de este taller es **analizar el rendimiento de un algoritmo genético aplicado al entorno `CartPole-v1` de la librería Gymnasium**, evaluando su comportamiento en términos de eficiencia computacional, consumo de recursos y desempeño algorítmico.

Los estudiantes aprenderán a **ejecutar un proyecto con entornos virtuales, interpretar métricas de rendimiento y relacionarlas con los estándares ISO 25010 e IEEE 829**.

---

## Materiales y Requisitos

- Python **3.10 o superior**
- PowerShell (Windows) o Bash (Linux/macOS)
- Conexión a Internet para instalar dependencias
- Archivos del proyecto:
  - `testing.py`
  - `setup_cartpole.ps1` (para Windows)
  - `setup_cartpole.sh` (para Linux/macOS)
  - `requirements.txt`
  - `README.md`

---

## Instrucciones del Taller

### Paso 1: Clonar o descargar el proyecto
Descarga o clona el proyecto en tu computadora en una carpeta local.  
Asegúrate de tener los archivos mencionados en el apartado anterior.

### Paso 2: Crear y activar el entorno virtual
Ejecuta el script correspondiente según tu sistema operativo:

#### En Windows (PowerShell)
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\run_taller.ps1
```

#### En Linux/macOS (Bash)
```bash
chmod +x setup_cartpole.sh
.\run_taller.sh
```

El script creará un entorno virtual, instalará las dependencias y ejecutará automáticamente el proyecto `testing.py`.

### Paso 3: Observar la ejecución del algoritmo genético
Durante la ejecución del script, observa cuidadosamente en consola:
- El número de **generaciones**.
- El **fitness promedio y máximo** por generación.
- El comportamiento del agente en el entorno `CartPole-v1`.

### Paso 4: Analizar el rendimiento del algoritmo
Ejecuta pruebas adicionales con las siguientes modificaciones:
1. Cambia el tamaño de la población en el código (`testing.py`).
2. Modifica el número de generaciones.
3. Ajusta la tasa de mutación y crossover.
4. Registra el tiempo total de ejecución con herramientas como `timeit` o `pytest-benchmark`.

### Paso 5: Realizar profiling del rendimiento
Ejecuta el siguiente comando para generar un perfil de rendimiento detallado:

```bash
python -m cProfile -o profile_results.prof testing.py
```

Puedes visualizar los resultados con:

```bash
python -m pstats profile_results.prof
```

Analiza qué funciones consumen más tiempo y cómo esto impacta la eficiencia general.

---

## Actividades y Preguntas de Análisis

Responde las siguientes preguntas en un documento o formulario indicado por el docente:

### 🔹 Sección B: Evaluación del Rendimiento

5. **Registra el tiempo de ejecución total del algoritmo genético** con una configuración de 20 generaciones y 50 individuos.  
   ¿Cómo cambia este tiempo si duplicas la población?

6. **Identifica las funciones que más tiempo consumen** según el reporte de `cProfile`.  
   ¿Qué conclusiones puedes sacar sobre la eficiencia del código?

8. **Propón una mejora algorítmica o técnica** (por ejemplo, uso de paralelismo, vectorización o caching) que podría optimizar la eficiencia del algoritmo genético.


