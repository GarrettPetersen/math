#!/usr/bin/env python3
"""Independent exhaustive verifier for the Wagner-graph counterexample."""

from graph_tools import (
    canonical_edge as edge,
    chromatic_index_at_most,
    degrees,
    is_connected,
)


def main():
    cycle_edges = {edge(i, (i + 1) % 8) for i in range(8)}
    opposite_edges = {edge(i, i + 4) for i in range(4)}
    wagner = cycle_edges | opposite_edges
    assert is_connected(wagner)
    assert set(degrees(wagner).values()) == {3}

    explicit_color_classes = [
        {edge(0, 1), edge(2, 3), edge(4, 5), edge(6, 7)},
        {edge(0, 7), edge(1, 2), edge(3, 4), edge(5, 6)},
        {edge(0, 4), edge(1, 5), edge(2, 6), edge(3, 7)},
    ]
    assert set().union(*explicit_color_classes) == wagner
    assert sum(map(len, explicit_color_classes)) == len(wagner) == 12
    for color_class in explicit_color_classes:
        assert len({vertex for e in color_class for vertex in e}) == 8

    h = {
        edge(1, 2), edge(2, 3), edge(3, 4), edge(4, 5),
        edge(5, 6), edge(6, 7), edge(1, 5), edge(2, 6),
        edge(3, 7), edge("x", 4), edge("x", "y"),
        edge("y", 1), edge("y", 7),
    }
    expected_split = (
        wagner - {edge(0, 1), edge(0, 4), edge(0, 7)}
        | {edge("y", 1), edge("x", 4), edge("y", 7), edge("x", "y")}
    )
    assert h == expected_split
    assert len(h) == 13
    assert is_connected(h)
    assert max(degrees(h).values()) == 3
    assert chromatic_index_at_most(sorted(h, key=str), 3) is None
    assert chromatic_index_at_most(sorted(h, key=str), 4) is not None

    q = h - {edge(2, 6)}
    assert len(q) == 12
    assert chromatic_index_at_most(sorted(q, key=str), 3) is None
    assert chromatic_index_at_most(sorted(q, key=str), 4) is not None

    petersen = {
        edge(0, 1), edge(0, 4), edge(0, 5), edge(1, 2), edge(1, 6),
        edge(2, 3), edge(2, 7), edge(3, 4), edge(3, 8), edge(4, 9),
        edge(5, 7), edge(5, 8), edge(6, 8), edge(6, 9), edge(7, 9),
    }
    augmented = q | {edge("z", "x"), edge("z", 2), edge("z", 6)}
    isomorphism = {
        "x": 0, "y": 1, 1: 2, 2: 3, "z": 4,
        4: 5, 7: 6, 5: 7, 3: 8, 6: 9,
    }
    mapped = {
        edge(isomorphism[left], isomorphism[right])
        for left, right in augmented
    }
    assert mapped == petersen
    assert chromatic_index_at_most(sorted(petersen, key=str), 3) is None
    assert chromatic_index_at_most(sorted(petersen, key=str), 4) is not None

    print("VERIFIED")
    print("Wagner graph: connected cubic Class 1, n=8, delta=3 > 8/3")
    print("Split graph H: chromatic index 4")
    print("H - edge(2,6): Petersen graph minus one vertex, chromatic index 4")
    print("Therefore edge(2,6) is noncritical and H is a counterexample.")


if __name__ == "__main__":
    main()
