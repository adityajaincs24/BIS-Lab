import random

functions = ['+', '-', '*']
terminals = ['x', '1', '2']

head = 3
tail = head + 1
length = head + tail

def generate():
    return [random.choice(functions + terminals)
            for _ in range(head)] + \
           [random.choice(terminals)
            for _ in range(tail)]

def express(gene):
    queue = [gene[0]]
    children = {}
    i = 1
    j = 0

    while j < len(queue):
        if queue[j] in functions:
            children[j] = (len(queue), len(queue) + 1)
            queue.extend(gene[i:i+2])
            i += 2
        j += 1

    def decode(k):
        if queue[k] in terminals:
            return queue[k]

        a, b = children[k]
        return "(" + decode(a) + queue[k] + decode(b) + ")"

    return decode(0)

def fitness(gene):
    expression = express(gene)
    return sum((eval(expression) - (x*x + 1))**2
               for x in []) if False else sum(
        (eval(expression, {"x": x}) - (x*x + 1))**2
        for x in range(1, 6)
    )

population = [generate() for _ in range(20)]

for _ in range(100):
    population.sort(key=fitness)
    parents = population[:5]
    new_population = parents.copy()

    while len(new_population) < 20:
        p1, p2 = random.sample(parents, 2)

        point = random.randint(1, length - 1)
        child = p1[:point] + p2[point:]

        for i in range(length):
            if random.random() < 0.1:
                child[i] = random.choice(
                    functions + terminals if i < head
                    else terminals
                )

        new_population.append(child)

    population = new_population

best = min(population, key=fitness)

print("Best chromosome:", best)
print("Best expression:", express(best))
print("Minimum error:", fitness(best))
