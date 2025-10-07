import cProfile
import pstats
from genetic_agent import GeneticAgent

if __name__ == "__main__":
    ga = GeneticAgent(env_name="CartPole-v1", population_size=50, generations=15)

    with cProfile.Profile() as pr:
        ga.run()

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.dump_stats("profile_gym.prof")
    stats.print_stats(15)
