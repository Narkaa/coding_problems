# Funding allocation - Step 2: multiple-choice knapsack.
# Each org gets exactly ONE tier: 0%, 50%, 75% or 100% of its request.
# Goal: highest total impact without going over the budget.
# Money is counted in $25 units so the table stays small.
# Score = impact * tier, so 75% of impact 90 = 6750, which means 67.50 (no rounding).

UNIT = 25
TIERS = [0, 50, 75, 100]

# (name, dollars asked, impact) -- made-up data
requests = [
    ("Robotics Club",  500, 90),
    ("Outdoor Club",   400, 72),
    ("Debate Society", 300, 65),
    ("Art Collective", 400, 60),
    ("Coding Club",    300, 55),
    ("Cultural Night", 300, 50),
]
budget = 1200

n = len(requests)
B = budget // UNIT

# dp[i][b] = best score using the first i requests with at most b units spent.
# pick[i][b] = tier chosen for request i-1 in that best answer.
dp = []
pick = []
for i in range(n + 1):
    dp.append([0] * (B + 1))
    pick.append([0] * (B + 1))

for i in range(1, n + 1):
    name, dollars, impact = requests[i - 1]
    for b in range(B + 1):
        best = -1
        for tier in TIERS:
            cost = dollars * tier // 100 // UNIT
            if cost <= b:
                score = dp[i - 1][b - cost] + impact * tier
                if score > best:
                    best = score
                    dp[i][b] = score
                    pick[i][b] = tier

# Traceback: read the saved tier, subtract its cost, go up one row.
b = B
chosen = [0] * n
for i in range(n, 0, -1):
    chosen[i - 1] = pick[i][b]
    b = b - requests[i - 1][1] * pick[i][b] // 100 // UNIT

spent = 0
for i in range(n):
    name, dollars, impact = requests[i]
    given = dollars * chosen[i] // 100
    spent = spent + given
    print(f"{name}: {chosen[i]}% = ${given}")
print(f"Spent ${spent} of ${budget}, total impact {dp[n][B] / 100:.2f}")
