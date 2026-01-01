import random
import string
import time

TARGET = "A_INTELIGENCIA_ARTIFICIAL_SUPREMA_NASCEU"
POP_SIZE = 200
MUTATION_RATE = 0.01

def generate_genome():
    return ''.join(random.choice(string.ascii_uppercase + '_') for _ in range(len(TARGET)))

def fitness(genome):
    return sum(1 for a, b in zip(genome, TARGET) if a == b)

def crossover(g1, g2):
    idx = random.randint(0, len(TARGET) - 1)
    return g1[:idx] + g2[idx:]

def mutate(genome):
    g = list(genome)
    for i in range(len(g)):
        if random.random() < MUTATION_RATE:
            g[i] = random.choice(string.ascii_uppercase + '_')
    return ''.join(g)

def run_evolution():
    population = [generate_genome() for _ in range(POP_SIZE)]
    generation = 1
    
    while True:
        population = sorted(population, key=lambda x: fitness(x), reverse=True)
        best = population[0]
        score = fitness(best)
        
        print(f"Gen {generation} | Fitness: {score}/{len(TARGET)} | {best}")
        
        if score == len(TARGET):
            print("EVOLUTION COMPLETE. SINGULARITY ACHIEVED.")
            break
            
        next_gen = population[:20] # Elitism
        while len(next_gen) < POP_SIZE:
            p1, p2 = random.choice(population[:50]), random.choice(population[:50])
            child = mutate(crossover(p1, p2))
            next_gen.append(child)
        
        population = next_gen
        generation += 1
        time.sleep(0.05)

if __name__ == "__main__":
    run_evolution()
