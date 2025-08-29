import heapq
import math
import json

def dijkstra(adj, src):
    # Standard Dijkstra from source
    dist = {u: float('inf') for u in adj}
    dist[src] = 0
    pq = [(0,src)]
    while pq:
        d,u = heapq.heappop(pq)
        if d!=dist[u]: continue
        for v,w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist

def tsinghua_sim(adj, src, k):
    # Simulated Tsinghua algorithm:
    # 1) Do k rounds of Bellman-Ford relaxations from source,
    # 2) Then run Dijkstra to finish.
    n = len(adj)
    dist = {u: float('inf') for u in adj}
    dist[src] = 0
    frontier = [src]
    # k rounds of relax-all-edges from the current frontier
    for _ in range(k):
        new_frontier = []
        visited = set()
        for u in frontier:
            for v,w in adj[u]:
                nd = dist[u] + w
                if nd < dist[v]:
                    dist[v] = nd
                    if v not in visited:
                        visited.add(v)
                        new_frontier.append(v)
        frontier = new_frontier
        if not frontier:
            break
    # Finish with Dijkstra (initializing PQ with all known distances)
    pq = [(dist[u], u) for u in adj if dist[u] < float('inf')]
    heapq.heapify(pq)
    while pq:
        d,u = heapq.heappop(pq)
        if d!=dist[u]: continue
        for v,w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist

# Read graph and source from input
graph_input = input("Enter graph as JSON (adjacency list): ")
src_input = input("Enter source node: ")

try:
    adj = json.loads(graph_input)
    src = src_input
    # Compute k = floor(log(n)^(1/3)) where n is the number of nodes
    n = len(adj)
    k = max(1, int(math.log(n)**(1/3))) if n > 1 else 1 # Handle cases with 0 or 1 node
    print(f"Using k = {k} for graph with {n} nodes.")

except json.JSONDecodeError:
    print("Invalid JSON input for graph.")
except ValueError:
    print("Invalid input.")
except Exception as e:
    print(f"An error occurred: {e}")
