from typing import List, Dict, DefaultDict
from collections import defaultdict


def festival_lineup(performances: List[List[str]]) -> List[str]:
    """
    Given a list of directed adjacent performer pairs [a, b], build an optimal
    sequence of performers that:
      - starts with the performer "starter"
      - uses all pairs exactly once in order (Eulerian path over a multigraph)
      - if multiple sequences are possible, returns the lexicographically
        smallest sequence (by comparing entire list)

    The function returns the list of performers in the visit order.
    """
    if not performances:
        return []

    # Build adjacency list with counts (multigraph), and track degrees
    graph: DefaultDict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
    out_deg: DefaultDict[str, int] = defaultdict(int)
    in_deg: DefaultDict[str, int] = defaultdict(int)

    for a, b in performances:
        graph[a][b] += 1
        out_deg[a] += 1
        in_deg[b] += 1
        # Ensure all nodes appear in degree maps
        _ = out_deg[b]; _ = in_deg[a]

    # We are guaranteed a solution starting at 'starter'.
    start = "starter"

    # For lexicographically smallest Eulerian path, traverse edges to the
    # smallest-available next node first. We'll maintain min-ordered lists.
    for a in list(graph.keys()):
        # Replace inner dict with a sorted list of (neighbor, remaining_count)
        # but we will keep as dict and maintain a sorted list of keys when used.
        pass

    # We'll implement Hierholzer's algorithm using recursion/stack.
    # At each node, iterate neighbors in lexicographic order while edges remain.
    result: List[str] = []

    def visit(node: str) -> None:
        if node in graph:
            # Get neighbors in lexicographic order repeatedly while edges remain.
            # Since we store counts, we need to attempt edges in sorted order each time.
            while True:
                # filter neighbors with remaining edges
                next_candidates = [n for n, c in graph[node].items() if c > 0]
                if not next_candidates:
                    break
                next_candidates.sort()
                nxt = next_candidates[0]
                # use one edge
                graph[node][nxt] -= 1
                out_deg[node] -= 1
                in_deg[nxt] -= 1
                visit(nxt)
        result.append(node)

    visit(start)

    # The Eulerian path will produce the path reversed
    lineup = result[::-1]

    # Validate we used all edges; if not, handle remaining disconnected nodes
    # by continuing from unused edges reachable from 'starter'. However, per
    # constraints/examples, input is valid and connected for a path.

    return lineup
