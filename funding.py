# Funding allocation - Step 1: plain 0/1 knapsack.
# Each org is either fully funded (100%) or not funded (0%).
# Goal: highest total impact without going over the budget.
# Money is counted in $25 units so the table stays small.

UNIT = 25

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

# dp[i][b] = best impact using the first i requests with at most b units spent.
dp = []
for i in range(n + 1):
    dp.append([0] * (B + 1))

for i in range(1, n + 1):
    name, dollars, impact = requests[i - 1]
    cost = dollars // UNIT
    for b in range(B + 1):
        # Option 1: do not fund this request.
        dp[i][b] = dp[i - 1][b]
        # Option 2: fund it fully, if it fits.
        if cost <= b:
            take = dp[i - 1][b - cost] + impact
            if take > dp[i][b]:
                dp[i][b] = take

# Traceback: if the value changed from the row above, that request was funded.
b = B
funded = [False] * n
for i in range(n, 0, -1):
    if dp[i][b] != dp[i - 1][b]:
        funded[i - 1] = True
        b = b - requests[i - 1][1] // UNIT

spent = 0
for i in range(n):
    name, dollars, impact = requests[i]
    if funded[i]:
        print(f"{name}: funded ${dollars}")
        spent = spent + dollars
    else:
        print(f"{name}: not funded")
print(f"Spent ${spent} of ${budget}, total impact {dp[n][B]}")
