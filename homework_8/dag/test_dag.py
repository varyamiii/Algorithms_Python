import unittest

from homework_8.dag.dag import analyze_dag


def assert_topological(test: unittest.TestCase, graph: dict, order: list) -> None:
    vertices = set(graph)
    for neighbors in graph.values():
        vertices.update(neighbors)
    test.assertEqual(set(order), vertices)
    test.assertEqual(len(order), len(vertices))
    position = {vertex: index for index, vertex in enumerate(order)}
    for vertex, neighbors in graph.items():
        for neighbor in neighbors:
            test.assertLess(position[vertex], position[neighbor])


def assert_cycle(test: unittest.TestCase, graph: dict, cycle: list) -> None:
    test.assertGreaterEqual(len(cycle), 2)
    test.assertEqual(cycle[0], cycle[-1])
    test.assertEqual(len(set(cycle[:-1])), len(cycle) - 1)
    for vertex, neighbor in zip(cycle, cycle[1:]):
        test.assertIn(neighbor, graph.get(vertex, []))


class DagTests(unittest.TestCase):
    def test_diamond_and_disconnected_graph(self) -> None:
        graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": [], "E": ["F"]}
        result = analyze_dag(graph)
        self.assertIsNone(result.cycle)
        assert_topological(self, graph, result.topological_order)

    def test_empty_and_isolated_vertices(self) -> None:
        self.assertEqual(analyze_dag({}).topological_order, [])
        graph = {1: [], 2: [], 3: []}
        assert_topological(self, graph, analyze_dag(graph).topological_order)

    def test_directed_three_vertex_cycle(self) -> None:
        graph = {"A": ["B"], "B": ["C"], "C": ["A"], "D": []}
        result = analyze_dag(graph)
        self.assertIsNone(result.topological_order)
        assert_cycle(self, graph, result.cycle)

    def test_self_loop_and_parallel_edges(self) -> None:
        graph = {1: [1, 1], 2: []}
        result = analyze_dag(graph)
        self.assertEqual(result.cycle, [1, 1])
        self.assertIsNone(result.topological_order)

    def test_cross_edge_is_not_a_cycle(self) -> None:
        graph = {1: [2, 2, 3], 2: [3], 3: []}
        result = analyze_dag(graph)
        self.assertIsNone(result.cycle)
        assert_topological(self, graph, result.topological_order)

    def test_cycle_in_separate_component(self) -> None:
        graph = {0: [1], 1: [], 2: [3], 3: [2]}
        result = analyze_dag(graph)
        self.assertIsNone(result.topological_order)
        assert_cycle(self, graph, result.cycle)

    def test_deep_chain_neighbor_only_and_input_unchanged(self) -> None:
        graph = {index: [index + 1] for index in range(1500)}
        original = {key: neighbors.copy() for key, neighbors in graph.items()}
        result = analyze_dag(graph)
        self.assertIsNone(result.cycle)
        assert_topological(self, graph, result.topological_order)
        self.assertEqual(graph, original)


if __name__ == "__main__":
    unittest.main()
