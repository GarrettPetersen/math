#!/usr/bin/env python3
"""Search regular graphs for a counterexample to Hilton--Zhao vertex splitting."""

import argparse
import itertools
import sys

import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Cadical195


def delta_edge_coloring(graph, degree):
    edges = [tuple(sorted(edge)) for edge in graph.edges()]
    edge_index = {edge: index for index, edge in enumerate(edges)}
    pool = IDPool()

    def variable(edge, color):
        return pool.id((edge_index[tuple(sorted(edge))], color))

    clauses = []
    for edge in edges:
        literals = [variable(edge, color) for color in range(degree)]
        clauses.extend(
            CardEnc.equals(literals, bound=1, vpool=pool, encoding=EncType.pairwise).clauses
        )
    for vertex in graph:
        incident = list(graph.edges(vertex))
        for color in range(degree):
            literals = [variable(edge, color) for edge in incident]
            clauses.extend(
                CardEnc.atmost(literals, bound=1, vpool=pool, encoding=EncType.pairwise).clauses
            )

    # Remove global color permutation symmetry at any full-degree vertex.
    anchor = next((vertex for vertex in graph if graph.degree(vertex) == degree), None)
    if anchor is None:
        raise RuntimeError("no maximum-degree anchor")
    for color, edge in enumerate(sorted(graph.edges(anchor))):
        clauses.append([variable(edge, color)])

    with Cadical195(bootstrap_with=clauses) as solver:
        if not solver.solve():
            return None
        model = set(literal for literal in solver.get_model() if literal > 0)
    return {
        edge: next(color for color in range(degree) if variable(edge, color) in model)
        for edge in edges
    }


def split_graph(graph, vertex, first_side):
    result = graph.copy()
    new_vertex = max(result) + 1
    result.add_node(new_vertex)
    for neighbor in first_side:
        result.remove_edge(vertex, neighbor)
        result.add_edge(new_vertex, neighbor)
    result.add_edge(vertex, new_vertex)
    return result


def canonical_split_sides(neighbors):
    # Interchanging the two split vertices identifies complementary partitions.
    first = neighbors[0]
    rest = neighbors[1:]
    for size in range(len(rest) + 1):
        for extra in itertools.combinations(rest, size):
            side = (first,) + extra
            if len(side) < len(neighbors):
                yield side


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()
    degree = args.degree
    seen = class_one = splits = deletion_tests = 0

    for line in sys.stdin.buffer:
        if line.startswith(b">") or not line.strip():
            continue
        graph = nx.from_graph6_bytes(line.strip())
        seen += 1
        if set(dict(graph.degree()).values()) != {degree} or not nx.is_connected(graph):
            raise RuntimeError("input graph does not meet regular/connected contract")
        coloring = delta_edge_coloring(graph, degree)
        if coloring is None:
            continue
        class_one += 1
        for vertex in graph:
            neighbors = sorted(graph.neighbors(vertex))
            for first_side in canonical_split_sides(neighbors):
                splits += 1
                split = split_graph(graph, vertex, first_side)
                for edge in list(split.edges()):
                    deletion_tests += 1
                    candidate = split.copy()
                    candidate.remove_edge(*edge)
                    if delta_edge_coloring(candidate, degree) is None:
                        print("COUNTEREXAMPLE")
                        print(f"base_graph6={line.strip().decode()}")
                        print(f"degree={degree} split_vertex={vertex} first_side={first_side}")
                        print(f"noncritical_edge={tuple(sorted(edge))}")
                        print(f"base_edges={sorted(tuple(sorted(e)) for e in graph.edges())}")
                        print(f"split_edges={sorted(tuple(sorted(e)) for e in split.edges())}")
                        print(f"base_coloring={coloring}")
                        return
        if seen % 1000 == 0:
            print(
                f"progress seen={seen} class_one={class_one} splits={splits} "
                f"deletion_tests={deletion_tests}",
                file=sys.stderr,
                flush=True,
            )
        if args.limit and seen >= args.limit:
            break
    print(
        f"NO_COUNTEREXAMPLE seen={seen} class_one={class_one} splits={splits} "
        f"deletion_tests={deletion_tests}"
    )


if __name__ == "__main__":
    main()
