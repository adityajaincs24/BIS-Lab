import random

data = [(1, 3), (2, 6), (3, 11), (4, 18)]

operators = ['+', '-', '*']
terminals = ['x', '1', '2', '3', '4']
genes = operators + terminals

population_size = 50
generations = 100
mutation_rate = 0.1

# Generate chromosome
def generate():
    return [random.choice(operators)] + [
        random.choice(genes) for _ in range(2)
    ] + [
        random.choice(terminals) for _ in range(4)
    ]

# Express chromosome into mathematical function
def express(chromosome):
    i = 0

    def build():
        nonlocal i
        gene = chromosome[i]
        i += 1

        if gene in operators:
            left = build()
            right = build()
            return f"({left}{gene}{right})"

        return gene

    return build()

# Calculate fitness (minimize error)
def fitness(chromosome):
    expression = express(chromosome)
    error = 0

    for x, y in data:
        predicted = eval(expression)
        error += (y - predicted) ** 2

    return error

# Initialize population
population = [generate() for _ in range(population_size)]

for _ in range(generations):

    population.sort(key=fitness)

    if fitness(population[0]) == 0:
        break

    parents = population[:10]
    new_population = parents.copy()

    while len(new_population) < population_size:

        p1, p2 = random.sample(parents, 2)

        # Crossover
        k = random.randint(1, 6)
        child = p1[:k] + p2[k:]

        # Mutation
        for i in range(7):
            if random.random() < mutation_rate:
                if i == 0:
                    child[i] = random.choice(operators)
                elif i < 3:
                    child[i] = random.choice(genes)
                else:
                    child[i] = random.choice(terminals)

        new_population.append(child)

    population = new_population

best = min(population, key=fitness)

print("Best function:", express(best))
print("Error:", fitness(best))
