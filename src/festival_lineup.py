from typing import List, Dict
from collections import defaultdict
from heapq import heappush, heappop


def festival_lineup(performances: List[List[str]]) -> List[str]:
    """
    Build the lexicographically smallest sequence of performers that uses every
    given consecutive pair exactly once, starting from "starter".

    This is equivalent to reconstructing an itinerary (directed Eulerian path)
    using all edges once, preferring the smallest lexicographic order.
    """
    # Build adjacency lists as min-heaps to always take the smallest next stop
    graph: Dict[str, List[str]] = defaultdict(list)
    for a, b in performances:
        heappush(graph[a], b)

    route: List[str] = []
    stack: List[str] = ["starter"]

    # Hierholzer's algorithm with lexical priority via heaps
    while stack:
        current = stack[-1]
        if graph[current]:
            stack.append(heappop(graph[current]))
        else:
            route.append(stack.pop())

    return route[::-1]
