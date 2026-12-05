# Explorations in Topological Data Analysis

Research exercises on persistent homology, multidimensional filtrations, and persistence-diagram matching.

## Topics

- Compute zero- and one-dimensional persistence for an annulus under a restricted filtration.
- Explore the extended Pareto grid of a projected torus.
- Investigate graph-based bottleneck matching between persistence diagrams.

## Implementation

[`bottleneck_distance.py`](bottleneck_distance.py) constructs a bipartite matching graph and searches candidate distance thresholds using NetworkX's Hopcroft–Karp algorithm.

```bash
pip install networkx
```

**Research status:** preliminary exercises and exploratory code. The matching routine currently uses Euclidean pairwise distances while its diagonal candidate thresholds use a different convention; it should not be treated as a validated implementation of the standard L-infinity bottleneck metric. Correctness tests and consistent diagonal matching remain future work.

The repository includes a worked exercise and reference material. Rights to third-party material remain with their respective holders.
