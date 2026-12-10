import unittest

from homework_8.graph.graph import connected_components


def canonical(components: list[list[object]]) -> set[frozenset[object]]:
    return {frozenset(component) for component in components}


class ConnectedComponentsTests(unittest.TestCase):
    def test_multiple_components(self) -> None:
        graph = {"A": ["B"], "B": ["A", "C"], "C": [], "D": ["E"], "F": []}
        self.assertEqual(
            canonical(connected_components(graph)),
            {frozenset({"A", "B", "C"}), frozenset({"D", "E"}), frozenset({"F"})},
        )

    def test_empty_and_isolated_vertices(self) -> None:
        self.assertEqual(connected_components({}), [])
        self.assertEqual(connected_components({1: [], 2: [], 3: []}), [[1], [2], [3]])

    def test_neighbor_only_and_one_sided_edges(self) -> None:
        self.assertEqual(
            canonical(connected_components({1: [2], 3: [2], 4: []})),
            {frozenset({1, 2, 3}), frozenset({4})},
        )

    def test_self_loops_parallel_edges_and_mixed_vertices(self) -> None:
        graph = {1: [1, "x", "x"], "x": [1], (2, 3): [(2, 3)]}
        self.assertEqual(
            canonical(connected_components(graph)),
            {frozenset({1, "x"}), frozenset({(2, 3)})},
        )

    def test_input_unchanged_and_long_chain(self) -> None:
        graph = {index: [index + 1] for index in range(1500)}
        original = {key: neighbors.copy() for key, neighbors in graph.items()}
        components = connected_components(graph)
        self.assertEqual(len(components), 1)
        self.assertEqual(set(components[0]), set(range(1501)))
        self.assertEqual(graph, original)


if __name__ == "__main__":
    unittest.main()
