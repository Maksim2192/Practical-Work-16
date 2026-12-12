import heapq


class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, city1, city2, distance):
        if city1 not in self.graph:
            self.graph[city1] = []

        if city2 not in self.graph:
            self.graph[city2] = []

        self.graph[city1].append((city2, distance))
        self.graph[city2].append((city1, distance))

    def dijkstra(self, start, finish):
        distances = {city: float('inf') for city in self.graph}
        distances[start] = 0

        previous = {}
        queue = [(0, start)]

        while queue:
            current_distance, current_city = heapq.heappop(queue)

            if current_distance > distances[current_city]:
                continue

            if current_city == finish:
                break

            for neighbor, weight in self.graph[current_city]:
                new_distance = current_distance + weight

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current_city

                    heapq.heappush(
                        queue, (new_distance, neighbor)
                    )

        path = []
        current = finish

        if distances[finish] == float('inf'):
            return None, float('inf')

        while current != start:
            path.append(current)
            current = previous[current]

        path.append(start)
        path.reverse()

        return path, distances[finish]

graph = Graph()

graph.add_edge("Київ", "Житомир", 140)
graph.add_edge("Київ", "Черкаси", 190)
graph.add_edge("Житомир", "Рівне", 190)
graph.add_edge("Черкаси", "Полтава", 230)
graph.add_edge("Рівне", "Львів", 210)
graph.add_edge("Полтава", "Харків", 140)
graph.add_edge("Львів", "Тернопіль", 130)
graph.add_edge("Харків", "Тернопіль", 600)

start_city = "Київ"
finish_city = "Харків"

path, distance = graph.dijkstra(start_city, finish_city)

if path is not None:
    print("Найкоротший маршрут доставки:")
    print(" -> ".join(path))
    print("Загальна відстань:", distance, "км")
else:
    print("Маршрут не знайдено")