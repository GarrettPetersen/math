#!/usr/bin/env python3
"""Verify that no smaller base graph gives a counterexample."""

from collections import Counter
from itertools import combinations

import networkx as nx

from graph_tools import chromatic_index_at_most


def delta_colorable(graph, delta):
    edges = sorted((tuple(sorted(edge)) for edge in graph.edges()), key=str)
    return chromatic_index_at_most(edges, delta) is not None


def split_graph(graph, vertex, first_side):
    result = graph.copy()
    new_vertex = max(result.nodes()) + 1
    result.add_node(new_vertex)
    for neighbor in first_side:
        result.remove_edge(vertex, neighbor)
        result.add_edge(new_vertex, neighbor)
    result.add_edge(vertex, new_vertex)
    return result


def canonical_split_sides(neighbors):
    """List partitions once, modulo interchanging the two split vertices."""
    first = neighbors[0]
    rest = neighbors[1:]
    for size in range(len(rest) + 1):
        for extra in combinations(rest, size):
            side = (first,) + extra
            if len(side) < len(neighbors):
                yield side


def is_delta_critical(graph, delta):
    if (
        not nx.is_connected(graph)
        or max(dict(graph.degree()).values()) != delta
        or delta_colorable(graph, delta)
    ):
        return False
    for edge in list(graph.edges()):
        deleted = graph.copy()
        deleted.remove_edge(*edge)
        if (
            max(dict(deleted.degree()).values()) != delta
            or not delta_colorable(deleted, delta)
        ):
            return False
    return True


def add_isomorphism_type(types, graph):
    if any(nx.is_isomorphic(graph, representative) for representative in types):
        return
    types.append(graph)


def main():
    base_graphs = []
    raw_splits = 0
    split_types = []
    type_counts = Counter()

    for graph in nx.graph_atlas_g():
        order = len(graph)
        if order < 2 or order >= 8 or not nx.is_connected(graph):
            continue
        degree_set = {degree for _, degree in graph.degree()}
        if len(degree_set) != 1:
            continue
        delta = next(iter(degree_set))
        if delta < 2 or 3 * delta <= order or not delta_colorable(graph, delta):
            continue

        base_graphs.append(graph.copy())
        local_types = []
        for vertex in graph:
            neighbors = sorted(graph.neighbors(vertex))
            for first_side in canonical_split_sides(neighbors):
                raw_splits += 1
                split = split_graph(graph, vertex, first_side)
                assert is_delta_critical(split, delta)
                add_isomorphism_type(local_types, split)
                add_isomorphism_type(split_types, split)
        type_counts[(order, delta)] += len(local_types)

    assert len(base_graphs) == 6
    assert raw_splits == 184
    assert len(split_types) == 10
    assert type_counts == Counter({
        (4, 2): 1,
        (4, 3): 1,
        (6, 3): 3,
        (6, 4): 3,
        (6, 5): 2,
    })

    print("MINIMALITY VERIFIED")
    print("Admissible base graphs of order < 8: 6")
    print("Canonical vertex splits tested: 184")
    print("Split-graph isomorphism types: 10")
    print("Every split graph is delta-critical.")
    print("Therefore the Wagner witness has minimum possible base order 8.")


if __name__ == "__main__":
    main()
