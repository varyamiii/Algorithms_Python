"""Поиск компонент связности обходом в ширину."""

from collections import deque
from collections.abc import Hashable


Vertex = Hashable


def connected_components(graph: dict[Vertex, list[Vertex]]) -> list[list[Vertex]]:
    """Возвращает компоненты неориентированного графа.

    Вершины, встречающиеся только в списках соседей, также учитываются.
    Ребро считается неориентированным, даже если записано лишь у одного конца.
    Порядок компонент и вершин задаётся порядком ключей и обхода соседей.
    """
    adjacency: dict[Vertex, list[Vertex]] = {vertex: [] for vertex in graph}
    for vertex, neighbors in graph.items():
        for neighbor in neighbors:
            adjacency.setdefault(neighbor, [])
            adjacency[vertex].append(neighbor)
            if neighbor != vertex:
                adjacency[neighbor].append(vertex)

    result: list[list[Vertex]] = []
    visited: set[Vertex] = set()
    for start in adjacency:
        if start in visited:
            continue
        component: list[Vertex] = []
        queue = deque([start])
        visited.add(start)
        while queue:
            vertex = queue.popleft()
            component.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        result.append(component)
    return result


def main() -> None:
    graph = {"A": ["B"], "B": ["A", "C"], "C": [], "D": ["E"], "F": []}
    print(connected_components(graph))


if __name__ == "__main__":
    main()
