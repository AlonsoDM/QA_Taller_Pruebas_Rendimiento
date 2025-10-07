# Ejecutar con: pytest -q --benchmark-only
from genetic_agent import GeneticAgent

def test_gym_algorithm_performance(benchmark):
    """
    Benchmark del rendimiento del ciclo genético sobre un entorno Gymnasium.
    Evalúa el tiempo total de entrenamiento y el rendimiento promedio.
    """
    ga = GeneticAgent(env_name="CartPole-v1", population_size=30, generations=10)

    @benchmark
    def run_ga():
        ga.run()