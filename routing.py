# Study space routing - Step 5: Dijkstra with weather cost and many targets.
# - Edge cost = walking minutes + penalty * outdoor minutes (penalty grows in the cold),
#   so cold weather prefers tunnels and skyways.
# - No single destination: stop at the first study space that has what the user needs.
# Opening hours are NOT handled yet (next step). Made-up demo data, not the real campus.

import heapq

# (name, study, quiet, outlets)
buildings = [
    ("Coffman Union",  True,  False, True),   # 0
    ("Northrop",       False, False, False),  # 1
    ("Tate Hall",      False, False, False),  # 2
    ("Smith Hall",     False, False, False),  # 3
    ("Walter Library", True,  True,  True),   # 4
    ("Lind Hall",      True,  True,  False),  # 5
    ("Keller Hall",    True,  True,  True),   # 6
]
# (a, b, minutes, outdoor minutes); works both ways
edges = [
    (0, 1, 5, 5),  # outdoor
    (1, 4, 3, 3),  # outdoor
    (0, 2, 7, 0),  # tunnel
    (2, 3, 4, 0),  # tunnel
    (3, 4, 3, 0),  # tunnel
    (2, 5, 5, 0),  # tunnel
    (5, 6, 2, 0),  # skyway
    (5, 6, 3, 3),  # outdoor
    (4, 6, 6, 6),  # outdoor
]
graph = []
for i in range(len(buildings)):
    graph.append([])
for a, b, minutes, outdoor in edges:
    graph[a].append((b, minutes, outdoor))
    graph[b].append((a, minutes, outdoor))


def find_study_space(start, temperature, need_quiet, need_outlets):
    penalty = 0
    if temperature < 0:
        penalty = min(2, -temperature / 15)  # +1 per 15 degrees below 0, max 2

    INF = float("inf")
    dist = [INF] * len(buildings)
    parent = [-1] * len(buildings)
    dist[start] = 0
    queue = [(0, start)]  # (cost, building)

    while queue:
        cost, node = heapq.heappop(queue)
        if cost > dist[node]:
            continue  # old queue entry, a cheaper one was already used
        name, study, quiet, outlets = buildings[node]

        # First good study space popped is the cheapest one.
        if study and (quiet or not need_quiet) and (outlets or not need_outlets):
            route = []
            while node != -1:
                route.append(buildings[node][0])
                node = parent[node]
            route.reverse()
            print(" -> ".join(route), f"(cost {cost:.1f})")
            return cost

        for nxt, minutes, outdoor in graph[node]:
            new_cost = cost + minutes + penalty * outdoor
            if new_cost < dist[nxt]:
                dist[nxt] = new_cost
                parent[nxt] = node
                heapq.heappush(queue, (new_cost, nxt))

    print("No study space found")
    return -1


# Start at Coffman, need quiet + outlets.
find_study_space(0, 10, True, True)   # warm: outdoor shortcut
find_study_space(0, -20, True, True)  # cold: tunnels
