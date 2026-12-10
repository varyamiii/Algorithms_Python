"""Итеративный DFS: цикл либо топологическая сортировка."""

from collections.abc import Hashable, Iterator
from typing import NamedTuple


Vertex = Hashable


class GraphResult(NamedTuple):
    """Ровно одно из полей содержит список; цикл замкнут повтором вершины."""

    cycle: list[Vertex] | None
    topological_order: list[Vertex] | None


def analyze_dag(graph: dict[Vertex, list[Vertex]]) -> GraphResult:
    """Возвращает один цикл либо топологический порядок всех вершин."""
    vertices = dict.fromkeys(graph)
    for neighbors in graph.values():
        for neighbor in neighbors:
            vertices.setdefault(neighbor, None)

    # 0 — не посещена, 1 — находится в текущем пути, 2 — завершена.
    state: dict[Vertex, int] = {}
    finished: list[Vertex] = []
    for start in vertices:
        if state.get(start, 0) != 0:
            continue
        state[start] = 1
        stack: list[tuple[Vertex, Iterator[Vertex]]] = [
            (start, iter(graph.get(start, [])))
        ]
        active_position: dict[Vertex, int] = {start: 0}
        while stack:
            vertex, neighbors = stack[-1]
            try:
                neighbor = next(neighbors)
            except StopIteration:
                stack.pop()
                del active_position[vertex]
                state[vertex] = 2
                finished.append(vertex)
                continue

            neighbor_state = state.get(neighbor, 0)
            if neighbor_state == 1:
                position = active_position[neighbor]
                cycle = [item for item, _ in stack[position:]] + [neighbor]
                return GraphResult(cycle=cycle, topological_order=None)
            if neighbor_state == 0:
                state[neighbor] = 1
                active_position[neighbor] = len(stack)
                stack.append((neighbor, iter(graph.get(neighbor, []))))

    finished.reverse()
    return GraphResult(cycle=None, topological_order=finished)


def main() -> None:
    dag = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    cyclic = {"A": ["B"], "B": ["C"], "C": ["A"]}
    print("DAG:", analyze_dag(dag))
    print("С циклом:", analyze_dag(cyclic))


if __name__ == "__main__":
    main()
