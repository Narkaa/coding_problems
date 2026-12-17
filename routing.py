# Study space routing - Step 6 (final): weather-aware modified Dijkstra with opening hours.
# - Edge cost = walking minutes + penalty * outdoor minutes (penalty grows in the cold).
# - Buildings and tunnels have opening hours; if we arrive early, we wait.
# - Stops at the first open study space with what the user needs (many targets).
# Each building keeps several labels (cost, time), because a cheaper route can arrive
# later and miss a closing time. A label is dropped only if another is cheaper-or-equal
# AND earlier-or-equal. Made-up demo data, not the real campus.

import heapq

# (name, opens, closes, study, quiet, outlets); times are minutes after midnight
buildings = [
    ("Coffman Union",  420, 1380, True,  False, True),   # 0
    ("Northrop",       420, 1320, False, False, False),  # 1
    ("Tate Hall",      360, 1380, False, False, False),  # 2
    ("Smith Hall",     360, 1320, False, False, False),  # 3
    ("Walter Library", 420, 1320, True,  True,  True),   # 4
    ("Lind Hall",      420, 1380, True,  True,  False),  # 5
    ("Keller Hall",    420, 1440, True,  True,  True),   # 6
]
# (a, b, minutes, outdoor minutes, opens, closes); works both ways
edges = [
    (0, 1, 5, 5, 0, 1440),    # outdoor
    (1, 4, 3, 3, 0, 1440),    # outdoor
    (0, 2, 7, 0, 360, 1380),  # tunnel
    (2, 3, 4, 0, 360, 1320),  # tunnel
    (3, 4, 3, 0, 420, 1320),  # tunnel
    (2, 5, 5, 0, 360, 1380),  # tunnel
    (5, 6, 2, 0, 420, 1320),  # skyway
    (5, 6, 3, 3, 0, 1440),    # outdoor
    (4, 6, 6, 6, 0, 1440),    # outdoor
]
graph = []
for i in range(len(buildings)):
    graph.append([])
for a, b, minutes, outdoor, opens, closes in edges:
    graph[a].append((b, minutes, outdoor, opens, closes))
    graph[b].append((a, minutes, outdoor, opens, closes))


def find_study_space(start, start_time, temperature, need_quiet, need_outlets):
    penalty = 0
    if temperature < 0:
        penalty = min(2, -temperature / 15)  # +1 per 15 degrees below 0, max 2

    labels = [(0, start_time, start, -1)]  # (cost, time, building, parent label)
    dead = [False]
    alive = []
    for i in range(len(buildings)):
        alive.append([])
    alive[start].append(0)
    queue = [(0, 0)]  # (cost, label id)

    while queue:
        cost, lid = heapq.heappop(queue)
        if dead[lid]:
            continue
        cost, time, node, parent = labels[lid]
        name, opens, closes, study, quiet, outlets = buildings[node]

        # First good study space popped is the cheapest one.
        if study and (quiet or not need_quiet) and (outlets or not need_outlets) and opens <= time < closes:
            route = []
            while lid != -1:
                route.append(f"{labels[lid][1] // 60:02d}:{labels[lid][1] % 60:02d} {buildings[labels[lid][2]][0]}")
                lid = labels[lid][3]
            route.reverse()
            print(" -> ".join(route), f"(cost {cost:.1f})")
            return cost

        for nxt, minutes, outdoor, e_open, e_close in graph[node]:
            arrive = max(time, e_open) + minutes          # wait for the connection if needed
            if arrive > e_close:
                continue
            arrive = max(arrive, buildings[nxt][1])       # wait for the building to open
            if arrive >= buildings[nxt][2]:
                continue
            new_cost = cost + minutes + penalty * outdoor

            # Skip if dominated; otherwise remove the labels it dominates.
            dominated = False
            for old in alive[nxt]:
                if labels[old][0] <= new_cost and labels[old][1] <= arrive:
                    dominated = True
            if dominated:
                continue
            keep = []
            for old in alive[nxt]:
                if new_cost <= labels[old][0] and arrive <= labels[old][1]:
                    dead[old] = True
                else:
                    keep.append(old)
            labels.append((new_cost, arrive, nxt, lid))
            dead.append(False)
            keep.append(len(labels) - 1)
            alive[nxt] = keep
            heapq.heappush(queue, (new_cost, len(labels) - 1))

    print("No open study space found")
    return -1


# Start at Coffman, need quiet + outlets.
find_study_space(0, 14 * 60, 10, True, True)       # warm: outdoor shortcut
find_study_space(0, 14 * 60, -20, True, True)      # cold: tunnels
find_study_space(0, 21 * 60 + 56, -20, True, True) # Walter closes 22:00 -> Keller
find_study_space(0, 6 * 60 + 45, -20, True, True)  # early: waits for the tunnel
