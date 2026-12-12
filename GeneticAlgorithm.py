import random


data = [
    (1, 2, 2),
    (2, 3, 6),
    (3, 1, 9),
    (4, 5, 20),
    (5, 2, 26),
    (6, 4, 39)
]

OPS = ['+', '-', '*', '**']
TERMINALS = ['x', 'y', '1', '2']

population_size = 40
generations = 60
mutation_rate = 0.15
head_length = 4
tail_length = head_length + 1
chromosome_length = head_length + tail_length

def make_chromosome():
    head = [random.choice(OPS + TERMINALS) for _ in range(head_length)]
    tail = [random.choice(TERMINALS) for _ in range(tail_length)]
    return head + tail

population = [make_chromosome() for _ in range(population_size)]

def decode(chromosome):
    tree = [[chromosome[0], []]]
    queue = [tree[0]]
    idx = 1

    while queue and idx < len(chromosome):
        curr = queue.pop(0)
        if curr[0] in OPS:
            for _ in range(2):
                child = [chromosome[idx], []]
                curr[1].append(child)
                queue.append(child)
                idx += 1

    def to_expr(node):
        sym, children = node
        if sym in TERMINALS:
            return sym
        left = to_expr(children[0])
        right = to_expr(children[1])
        return f"({left} {sym} {right})"

    return to_expr(tree[0])

def fitness(chromosome):
    expr = decode(chromosome)
    total_error = 0
    for x, y, target in data:
        try:
            pred = eval(expr, {"__builtins__": {}}, {"x": x, "y": y})
            if isinstance(pred, complex) or abs(pred) > 1e6:
                return 0.0
            total_error += (target - pred) ** 2
        except Exception:
            return 0.0
    mse = total_error / len(data)
    return 1.0 / (1.0 + mse)

for gen in range(generations):
    population.sort(key=fitness, reverse=True)
    parents = population[:4]
    new_population = parents.copy()

    while len(new_population) < population_size:
        p1, p2 = random.sample(parents, 2)
        point = random.randint(1, chromosome_length - 1)
        child = p1[:point] + p2[point:]

        for i in range(chromosome_length):
            if random.random() < mutation_rate:
                if i < head_length:
                    child[i] = random.choice(OPS + TERMINALS)
                else:
                    child[i] = random.choice(TERMINALS)

        new_population.append(child)

    population = new_population

best = max(population, key=fitness)
best_expr = decode(best)
predictions = [eval(best_expr, {"__builtins__": {}}, {"x": x, "y": y}) for x, y, _ in data]

print("Inputs (x, y):", [(x, y) for x, y, _ in data])
print("Best chromosome:", best)
print("Evolved expression:", best_expr)
print("Maximum fitness:", round(fitness(best), 6))
print("Min predicted output:", min(predictions))
print("Max predicted output:", max(predictions))
