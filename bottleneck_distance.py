import math
from itertools import product
import networkx as nx

def euclidean(a, b):
    """Compute Euclidean distance between two points a and b."""
    return math.hypot(a[0] - b[0], a[1] - b[1])

def project_to_diagonal(p):
    """Project a point p = (b, d) to the diagonal point ((b+d)/2, (b+d)/2)."""
    mid = (p[0] + p[1]) / 2
    return (mid, mid)

def can_match_with_threshold(D1, D2, t):
    """
    Check if persistence diagrams D1 and D2 can be matched with bottleneck threshold t.
    Constructs a bipartite graph between X = D1 + diag(D2) and Y = D2 + diag(D1).
    Returns True if there is a perfect matching.
    """
    # Build node lists
    n1, n2 = len(D1), len(D2)
    X = [('p1', i, D1[i]) for i in range(n1)] + [('d2', j, project_to_diagonal(D2[j])) for j in range(n2)]
    Y = [('p2', j, D2[j]) for j in range(n2)] + [('d1', i, project_to_diagonal(D1[i])) for i in range(n1)]

    G = nx.Graph()
    # Add bipartite nodes
    for x in X:
        G.add_node(('X', x[0], x[1]), bipartite=0)
    for y in Y:
        G.add_node(('Y', y[0], y[1]), bipartite=1)

    # Add edges where distance <= t
    for x in X:
        for y in Y:
            if euclidean(x[2], y[2]) <= t:
                G.add_edge(('X', x[0], x[1]), ('Y', y[0], y[1]))

    matching = nx.algorithms.bipartite.matching.hopcroft_karp_matching(G, top_nodes=[('X', x[0], x[1]) for x in X])
    # matching is a dict with node->partner, count edges by half
    matched = len([n for n in matching if n[0] == 'X'])
    # We need |X| matches
    return matched == len(X)


def bottleneck_distance(D1, D2, epsilon=1e-6):
    """
    Compute the bottleneck distance between two persistence diagrams D1 and D2.
    Uses binary search on sorted candidate thresholds.
    """
    # Candidate distances: distances between all p in D1 and all q in D2
    distances = [euclidean(p, q) for p, q in product(D1, D2)]
    # Distances to diagonal
    diag1 = [(p[1] - p[0]) / 2.0 for p in D1]
    diag2 = [(q[1] - q[0]) / 2.0 for q in D2]
    candidates = sorted(set(distances + diag1 + diag2))

    lo, hi = 0, len(candidates) - 1
    result = candidates[hi]

    while lo <= hi:
        mid = (lo + hi) // 2
        t = candidates[mid]
        if can_match_with_threshold(D1, D2, t):
            result = t
            hi = mid - 1
        else:
            lo = mid + 1
    return result
