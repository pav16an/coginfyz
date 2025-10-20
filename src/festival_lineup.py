from __future__ import annotations
from typing import List, Dict
from collections import defaultdict
import heapq


def festival_lineup(performances: List[List[str]]) -> List[str]:
    """Construct the optimal lineup starting from 'starter'.

    Each item in ``performances`` is a pair [a, b] meaning performer ``a`` is
    followed immediately by performer ``b``. The result should:
      - Start with 'starter'
      - Use every given pair exactly once (directed)
      - Be the lexicographically smallest valid sequence when multiple exist

    This is equivalent to finding a lexicographically smallest Eulerian path
    in a directed multigraph starting from 'starter'. We use Hierholzer's
    algorithm with min-heaps per node to always take the smallest available
    next edge.
    """
    graph: Dict[str, List[str]] = defaultdict(list)

    # Build directed multigraph with lexicographic selection via min-heaps
    for a, b in performances:
        heapq.heappush(graph[a], b)
        # Ensure all nodes appear in the graph, even if they have no outgoing edges
        if b not in graph:
            graph[b] = graph[b]  # no-op access to initialize default list

    route: List[str] = []

    def visit(node: str) -> None:
        heap = graph[node]
        while heap:
            nxt = heapq.heappop(heap)
            visit(nxt)
        route.append(node)

    visit("starter")
    route.reverse()
    return route

__all__ = ["festival_lineup"]
