# Funding allocation - Step 4: multiple-choice knapsack + travel cap + "why".
# Each org gets exactly ONE tier: 0%, 50%, 75% or 100% of its request.
# Limits: the total budget, AND a separate cap on travel spending.
# For each org we also explain WHY it got its tier: we re-solve with that org
# forced to each other tier and show how much lower the best total would be.
# Money is counted in $25 units. Score = impact * tier (75% of 90 = 6750 = 67.50).

UNIT = 25
TIERS = [0, 50, 75, 100]


def solve(requests, budget, travel_cap, forced=-1, forced_tier=0):
    # Returns (best score, chosen tiers). If forced != -1, request number
    # "forced" may only get "forced_tier". Returns (-1, None) if impossible.
    n = len(requests)
    B = budget // UNIT
    T = travel_cap // UNIT

    # dp[i][b][t] = best score using the first i requests, with at most b units
    # spent in total and at most t units on travel. -1 = impossible.
    # pick[i][b][t] = tier chosen for request i-1 in that best answer.
    dp = []
    pick = []
    for i in range(n + 1):
        dp.append([])
        pick.append([])
        for b in range(B + 1):
            dp[i].append([-1] * (T + 1))
            pick[i].append([0] * (T + 1))
    for b in range(B + 1):
        for t in range(T + 1):
            dp[0][b][t] = 0

    for i in range(1, n + 1):
        name, travel, dollars, impact = requests[i - 1]
        for b in range(B + 1):
            for t in range(T + 1):
                for tier in TIERS:
                    if i - 1 == forced and tier != forced_tier:
                        continue
                    cost = dollars * tier // 100 // UNIT
                    travel_cost = 0
                    if travel:
                        travel_cost = cost
                    if cost > b or travel_cost > t:
                        continue
                    before = dp[i - 1][b - cost][t - travel_cost]
                    if before < 0:
                        continue
                    score = before + impact * tier
                    if score > dp[i][b][t]:
                        dp[i][b][t] = score
                        pick[i][b][t] = tier

    if dp[n][B][T] < 0:
        return -1, None

    # Traceback: read the saved tier, subtract its cost, go up one row.
    b = B
    t = T
    chosen = [0] * n
    for i in range(n, 0, -1):
        name, travel, dollars, impact = requests[i - 1]
        tier = pick[i][b][t]
        chosen[i - 1] = tier
        cost = dollars * tier // 100 // UNIT
        b = b - cost
        if travel:
            t = t - cost
    return dp[n][B][T], chosen


# (name, is travel?, dollars asked, impact) -- made-up data
requests = [
    ("Robotics Club",  False, 500, 90),
    ("Outdoor Club",   True,  400, 72),
    ("Debate Society", True,  300, 65),
    ("Art Collective", False, 400, 60),
    ("Coding Club",    False, 300, 55),
    ("Cultural Night", False, 300, 50),
]
budget = 1200
travel_cap = 400

best, chosen = solve(requests, budget, travel_cap)

spent = 0
travel_spent = 0
for i in range(len(requests)):
    name, travel, dollars, impact = requests[i]
    given = dollars * chosen[i] // 100
    spent = spent + given
    if travel:
        travel_spent = travel_spent + given
    print(f"{name}: {chosen[i]}% = ${given}")
    # Why: what would the best total be if this org got a different tier?
    for tier in TIERS:
        if tier != chosen[i]:
            score, other = solve(requests, budget, travel_cap, i, tier)
            if score < 0:
                print(f"    {tier}%: not possible (over a limit)")
            else:
                print(f"    {tier}%: total would be {(best - score) / 100:.2f} lower")

print(f"Spent ${spent} of ${budget}, travel ${travel_spent} of ${travel_cap}")
print(f"Total impact {best / 100:.2f}")
