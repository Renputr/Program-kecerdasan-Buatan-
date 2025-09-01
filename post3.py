import random
from ai_pkg import Graph, Node, Problem, argmax_random_tie


city_map = Graph(
    {
        'Sibiu': {'Sibiu': 0, 'Fagaras': 99, 'Rimnicu': 80, 'Bucharest': 232, 'Craiova': 175, 'Pitesti': 143},
        'Fagaras': {'Sibiu': 99, 'Fagaras': 0, 'Bucharest': 211, 'Rimnicu': 81, 'Pitesti': 82, 'Craiova': 169},
        'Rimnicu': {'Sibiu': 80, 'Rimnicu': 0, 'Pitesti': 97, 'Craiova': 146, 'Fagaras': 81, 'Bucharest': 186},
        'Pitesti': {'Sibiu': 143, 'Pitesti': 0, 'Rimnicu': 97, 'Craiova': 138, 'Bucharest': 101, 'Fagaras': 82},
        'Craiova': {'Sibiu': 175, 'Craiova': 0, 'Rimnicu': 146, 'Pitesti': 138, 'Bucharest': 152, 'Fagaras': 169},
        'Bucharest': {'Sibiu': 232, 'Bucharest': 0, 'Fagaras': 211, 'Pitesti': 101, 'Craiova': 152, 'Rimnicu': 186}
    },
    directed=False
)


distances = {}

class TSPProblem(Problem):
    def generate_neighbour(self, state):
        neighbour_state = state[:]
        left = random.randint(0, len(neighbour_state) - 1)
        right = random.randint(0, len(neighbour_state) - 1)
        if left > right:
            left, right = right, left
        neighbour_state[left:right + 1] = list(reversed(neighbour_state[left:right + 1]))
        return neighbour_state

    def actions(self, state):
        return [self.generate_neighbour(state)]

    def result(self, state, action):
        return action

    def path_cost(self, state):
        cost = 0
        for i in range(len(state) - 1):
            current_city = state[i]
            next_city = state[i + 1]
            cost += distances[current_city][next_city]
        cost += distances[state[-1]][state[0]]  # Kembali ke kota awal
        return cost

    def value(self, state):
        return -1 * self.path_cost(state)  # Menggunakan nilai negatif untuk memaksimalkan

def hill_climbing(problem):
    current = Node(problem.initial)
    while True:
        neighbors = [Node(problem.generate_neighbour(current.state)) for _ in range(100)]
        neighbor = argmax_random_tie(neighbors, key=lambda node: problem.value(node.state))
        if problem.value(neighbor.state) <= problem.value(current.state):
            break
        current = neighbor
    return current.state

if __name__ == '__main__':
    all_cities = list(city_map.graph_dict.keys())  # Mengisi all_cities dengan nama kota
    for city_1 in city_map.graph_dict.keys():
        distances[city_1] = {}
        for city_2 in city_map.graph_dict.keys():
            if city_1 == city_2:
                distances[city_1][city_2] = 0
            elif city_2 in city_map.graph_dict[city_1]:
                distances[city_1][city_2] = city_map.graph_dict[city_1][city_2]
            else:
                distances[city_1][city_2] = float('inf')
    random.shuffle(all_cities)  
    problem = TSPProblem(initial=all_cities.copy())

    best_path = hill_climbing(problem)
    print("Best path found:", best_path)
    print("Path cost:", problem.path_cost(best_path))
                