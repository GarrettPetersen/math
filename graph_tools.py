"""Small graph utilities shared by the reproducibility scripts."""

from collections import defaultdict


def canonical_edge(left, right):
    return tuple(sorted((left, right), key=str))


def chromatic_index_at_most(edges, colors):
    """Return one proper edge coloring, or None if no coloring exists."""
    incident = defaultdict(list)
    for index, (left, right) in enumerate(edges):
        incident[left].append(index)
        incident[right].append(index)

    order = sorted(
        range(len(edges)),
        key=lambda index: -sum(len(incident[v]) for v in edges[index]),
    )
    assigned = [-1] * len(edges)
    used = defaultdict(set)

    def extend(position):
        if position == len(order):
            return assigned.copy()
        index = order[position]
        left, right = edges[index]
        for color in range(colors):
            if color in used[left] or color in used[right]:
                continue
            assigned[index] = color
            used[left].add(color)
            used[right].add(color)
            result = extend(position + 1)
            if result is not None:
                return result
            used[left].remove(color)
            used[right].remove(color)
            assigned[index] = -1
        return None

    return extend(0)


def degrees(edges):
    result = defaultdict(int)
    for left, right in edges:
        result[left] += 1
        result[right] += 1
    return dict(result)


def is_connected(edges):
    adjacency = defaultdict(set)
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    start = next(iter(adjacency))
    reached = {start}
    pending = [start]
    while pending:
        current = pending.pop()
        for neighbor in adjacency[current] - reached:
            reached.add(neighbor)
            pending.append(neighbor)
    return len(reached) == len(adjacency)
