import math
import unittest

from homework_8.dijkstra.dijkstra import dijkstra


class DijkstraTests(unittest.TestCase):
    def test_shorter_path_through_intermediate_vertex(self) -> None:
        graph = {
            "A": [("B", 4), ("C", 1)],
            "B": [("D", 1)],
            "C": [("B", 2), ("D", 5)],
            "D": [],
            "E": [],
        }
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "B": 3, "C": 1, "D": 4, "E": math.inf})

    def test_zero_and_parallel_edges(self) -> None:
        graph = {0: [(1, 9), (1, 0), (2, 5)], 1: [(2, 2)], 2: []}
        self.assertEqual(dijkstra(graph, 0), {0: 0, 1: 0, 2: 2})

    def test_fractional_weights_and_zero_weight_cycle(self) -> None:
        graph = {"A": [("B", 0.5)], "B": [("A", 0), ("C", 1.25)], "C": []}
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "B": 0.5, "C": 1.75})

    def test_neighbor_only_start_and_directed_edges(self) -> None:
        graph = {"A": [("B", 2)], "C": []}
        self.assertEqual(dijkstra(graph, "B"), {"A": math.inf, "C": math.inf, "B": 0})
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "C": math.inf, "B": 2})

    def test_equal_distances_with_incomparable_vertex_types(self) -> None:
        graph = {"start": [(1, 1), ((2, 3), 1)], 1: [], (2, 3): []}
        self.assertEqual(dijkstra(graph, "start"), {"start": 0, 1: 1, (2, 3): 1})

    def test_single_vertex_and_missing_start(self) -> None:
        self.assertEqual(dijkstra({"A": []}, "A"), {"A": 0})
        for graph in ({}, {"A": []}):
            with self.subTest(graph=graph):
                with self.assertRaises(ValueError):
                    dijkstra(graph, "missing")

    def test_invalid_weights_even_in_unreachable_component(self) -> None:
        for weight in (-1, float("nan"), float("inf"), -float("inf")):
            with self.subTest(weight=weight):
                with self.assertRaises(ValueError):
                    dijkstra({"A": [], "B": [("C", weight)]}, "A")

    def test_large_integer_weights_and_input_unchanged(self) -> None:
        huge = 10**400
        graph = {"A": [("B", huge)], "B": [("C", 1)]}
        original = {key: edges.copy() for key, edges in graph.items()}
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "B": huge, "C": huge + 1})
        self.assertEqual(graph, original)


if __name__ == "__main__":
    unittest.main()
