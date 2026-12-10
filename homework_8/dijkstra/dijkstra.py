"""Алгоритм Дейкстры для ориентированного взвешенного графа."""

from collections.abc import Hashable
from heapq import heappop, heappush
from itertools import count
from math import inf, isfinite


Vertex = Hashable
Weight = int | float


def dijkstra(
    graph: dict[Vertex, list[tuple[Vertex, Weight]]],
    start: Vertex,
) -> dict[Vertex, Weight]:
    """Возвращает длины кратчайших путей от start до всех вершин.

    Недостижимым вершинам соответствует math.inf. Вершина start должна
    присутствовать среди ключей либо целей рёбер. Веса конечны и неотрицательны.
    """
    distances: dict[Vertex, Weight] = {vertex: inf for vertex in graph}
    for edges in graph.values():
        for neighbor, weight in edges:
            if weight < 0 or (isinstance(weight, float) and not isfinite(weight)):
                raise ValueError("веса рёбер должны быть конечными и неотрицательными")
            distances.setdefault(neighbor, inf)

    if start not in distances:
        raise ValueError("начальная вершина отсутствует в графе")

    distances[start] = 0
    # Счётчик исключает сравнение вершин при равных расстояниях.
    serial = count()
    heap: list[tuple[Weight, int, Vertex]] = [(0, next(serial), start)]
    while heap:
        distance, _, vertex = heappop(heap)
        if distance != distances[vertex]:
            continue
        for neighbor, weight in graph.get(vertex, []):
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(heap, (candidate, next(serial), neighbor))
    return distances


def main() -> None:
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
        "E": [],
    }
    print(dijkstra(graph, "A"))


if __name__ == "__main__":
    main()
