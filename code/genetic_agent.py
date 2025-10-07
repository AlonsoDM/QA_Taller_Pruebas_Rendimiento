import gymnasium as gym
import numpy as np
import random
from typing import List, Tuple

class GeneticAgent:
    """
    Algoritmo genético que entrena un agente dentro de un entorno de Gymnasium.
    Cada individuo representa un conjunto de pesos de una política lineal.
    """
    def __init__(self, env_name="CartPole-v1", population_size=50, mutation_rate=0.05, generations=30):
        self.env_name = env_name
        self.env = gym.make(env_name)
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.generations = generations
        self.input_size = self.env.observation_space.shape[0]
        self.output_size = self.env.action_space.n

    def policy(self, weights: np.ndarray, obs: np.ndarray) -> int:
        """
        Política simple: selecciona la acción basada en una red lineal (sin aprendizaje).
        """
        logits = np.dot(obs, weights)
        return int(np.argmax(logits))

    def evaluate(self, weights: np.ndarray, episodes: int = 3) -> float:
        """
        Evalúa un individuo (política) ejecutando el entorno varias veces.
        El fitness es el promedio de recompensas totales.
        """
        total_reward = 0.0
        for _ in range(episodes):
            obs, _ = self.env.reset()
            done = False
            while not done:
                action = self.policy(weights, obs)
                obs, reward, terminated, truncated, _ = self.env.step(action)
                done = terminated or truncated
                total_reward += reward
        return total_reward / episodes

    def initialize_population(self) -> List[np.ndarray]:
        """
        Inicializa una población aleatoria de políticas.
        Cada individuo tiene un vector de pesos (input_size x output_size).
        """
        return [np.random.randn(self.input_size, self.output_size) for _ in range(self.population_size)]

    def selection(self, population: List[np.ndarray], fitnesses: List[float]) -> List[np.ndarray]:
        """
        Selección de los mejores individuos (elitismo).
        """
        sorted_indices = np.argsort(fitnesses)[::-1]
        survivors = [population[i] for i in sorted_indices[: len(population)//2]]
        return survivors

    def crossover(self, parents: List[np.ndarray]) -> List[np.ndarray]:
        """
        Crossover promedio entre pares de padres.
        """
        children = []
        while len(children) + len(parents) < self.population_size:
            p1, p2 = random.sample(parents, 2)
            alpha = random.random()
            child = alpha * p1 + (1 - alpha) * p2
            children.append(child)
        return parents + children

    def mutate(self, population: List[np.ndarray]) -> List[np.ndarray]:
        """
        Aplica mutaciones gaussianas a los pesos.
        """
        for i in range(len(population)):
            if random.random() < self.mutation_rate:
                noise = np.random.normal(0, 0.1, size=population[i].shape)
                population[i] += noise
        return population

    def run(self):
        """
        Ejecuta el ciclo evolutivo principal.
        """
        population = self.initialize_population()
        best_fitness = -float("inf")
        best_individual = None

        for gen in range(self.generations):
            fitnesses = [self.evaluate(ind) for ind in population]
            avg_fitness = np.mean(fitnesses)
            print(f"Generación {gen+1}/{self.generations} | Fitness Promedio: {avg_fitness:.2f}")

            if max(fitnesses) > best_fitness:
                best_fitness = max(fitnesses)
                best_individual = population[np.argmax(fitnesses)]

            parents = self.selection(population, fitnesses)
            offspring = self.crossover(parents)
            population = self.mutate(offspring)

        print(f"🏆 Mejor Fitness final: {best_fitness:.2f}")
        return best_individual, best_fitness


if __name__ == "__main__":
    ga = GeneticAgent(env_name="CartPole-v1", generations=20)
    best, score = ga.run()
    print(f"Final Score: {score}")