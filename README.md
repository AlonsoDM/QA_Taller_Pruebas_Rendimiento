# Control de CartPole con Algoritmos Genéticos y Gymnasium

Este proyecto implementa un **algoritmo genético (AG)** para aprender a controlar el entorno clásico **CartPole-v1** proporcionado por la librería [`gymnasium`](https://gymnasium.farama.org/).  
A diferencia de los métodos tradicionales de aprendizaje por refuerzo (como Q-Learning o Deep Q-Networks), este enfoque utiliza **principios evolutivos** inspirados en la biología para optimizar el comportamiento del agente.

---

## Fundamento Teórico

Los **algoritmos genéticos (AG)** son técnicas de optimización y búsqueda inspiradas en la **selección natural de Darwin**.  
Cada posible solución (en este caso, una política de control del CartPole) se representa como un **individuo** dentro de una **población**.  
Mediante operadores como:

- **Selección:** elige los mejores individuos según su rendimiento (fitness).
- **Cruzamiento (crossover):** combina genes de los padres para crear descendencia.
- **Mutación:** introduce variaciones aleatorias para explorar nuevas soluciones.

… el sistema **evoluciona generaciones sucesivas de soluciones** hasta encontrar una política óptima o suficientemente buena.

En este proyecto, el **fitness** de cada individuo se calcula con base en la **duración promedio del equilibrio** del poste en el entorno `CartPole-v1`.  
El objetivo del algoritmo genético es maximizar esa duración.

---

## Relación con la Teoría Aplicada

Este trabajo pone en práctica varios conceptos teóricos de **inteligencia artificial y aprendizaje evolutivo**:

1. **Representación genética:**  
   Cada individuo codifica los pesos o reglas de decisión que el agente usará en el entorno.

2. **Evaluación con entornos simulados:**  
   Gymnasium proporciona un entorno estandarizado y reproducible (`CartPole-v1`) para medir el rendimiento de cada agente.

3. **Optimización sin gradiente:**  
   A diferencia de los métodos basados en derivadas (como el aprendizaje profundo), los AG exploran el espacio de soluciones mediante búsqueda estocástica.

4. **Evolución iterativa:**  
   A través de múltiples generaciones, los individuos adaptan su comportamiento para lograr un equilibrio más estable del sistema.

En resumen, el proyecto combina **teoría evolutiva**, **simulación física** y **aprendizaje automático sin supervisión directa**.

---

## Requisitos Previos

- Python **3.10 o superior**
- Acceso a **PowerShell (Windows)** o **Bash (Linux/macOS)**
- Conexión a Internet (para instalar dependencias)

---

## Instrucciones de Ejecución

El proyecto incluye scripts automatizados para crear un entorno virtual, instalar dependencias y ejecutar el simulador.

---

### En Windows (PowerShell)

Ejecuta los siguientes comandos en el mismo directorio del proyecto:

```powershell
# 1. Dar permisos de ejecución (si es necesario)
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# 2. Ejecutar el script de instalación y ejecución
.\run_taller.ps1
```

Este script realiza automáticamente los pasos siguientes:

1. Crea un entorno virtual llamado `venv_cartpole`.
2. Activa el entorno virtual.
3. Actualiza `pip` y `setuptools`.
4. Instala `gymnasium` con el entorno clásico `classic_control`.
5. Instala las dependencias del archivo `requirements.txt`.
6. Ejecuta el script principal `testing.py`.

---

### En Linux o macOS (Bash)

Ejecuta los comandos siguientes desde la terminal:

```bash
# Dar permisos de ejecución al script
chmod +x run_taller.sh

# Ejecutar el script
./run_taller.sh
```

El comportamiento es equivalente al del script para Windows.

---

## Ejecución del Algoritmo

El script `testing.py`:
- Inicializa una población de individuos (agentes).
- Evalúa su rendimiento en el entorno `CartPole-v1` usando Gymnasium.
- Aplica operadores genéticos (selección, cruce y mutación).
- Itera durante varias generaciones hasta que el agente aprende a mantener el equilibrio del poste.

Durante la ejecución, se mostrará información sobre:
- La **generación actual**.
- El **fitness promedio y máximo**.
- La **duración promedio del equilibrio** alcanzado.

---

## Posibles Extensiones

- Aplicar el mismo algoritmo genético a otros entornos de `gymnasium` (por ejemplo, `MountainCar-v0`, `LunarLander-v2`).
- Hibridar el AG con técnicas de **aprendizaje por refuerzo profundo**.
- Introducir una **mutación adaptativa** para ajustar dinámicamente la tasa de mutación según el progreso.
- Añadir **visualización en tiempo real** de la evolución del fitness.

---

## Referencias Bibliográficas

1. D. E. Goldberg, *Genetic Algorithms in Search, Optimization, and Machine Learning*, Addison-Wesley, 1989.  
2. K. A. De Jong, *Evolutionary Computation: A Unified Approach*, MIT Press, 2006.

---

