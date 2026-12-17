# Student Government Algorithms (CSCI 4041)

Run with Python 3: `python funding.py` and `python routing.py`. All data is made up for the demo.

## Funding allocation (dynamic programming)

`funding.py` decides how much money each student org gets from a fixed budget so that the total impact is as high as possible. It is a multiple-choice knapsack: each org gets exactly one tier (0%, 50%, 75% or 100% of what it asked for), and travel requests also have their own spending cap. Money is counted in $25 units, and the table `dp[i][b][t]` stores the best impact using the first `i` orgs with at most `b` units spent in total and `t` units spent on travel. After filling the table, the program goes backwards to find which tier each org got. To explain the result, it solves the problem again with each org forced to its other tiers and prints how much lower the total would be. With a $1200 budget and a $400 travel cap, the best total impact is 225.00. It runs in O(n · B · T) time for one solve, where B and T are the budget and travel cap in $25 units.

## Study space routing (graph)

`routing.py` finds the nearest open study space on a small example map of East Bank buildings connected by outdoor paths, tunnels and skyways. It uses a modified Dijkstra. The cost of a walk is its minutes plus an extra penalty for each outdoor minute when it is cold, so cold weather makes the route use tunnels. Buildings and tunnels have opening hours; you can only use them while open, and if you arrive early you wait. The search stops at the first study space that is open and has what you need (quiet, outlets). Because a cheaper route can arrive too late, each building keeps several (cost, time) options instead of one distance, and an option is only dropped if another one is both cheaper and earlier. The demo shows a warm route outside, a cold route through tunnels, a late-night route to Keller Hall because Walter Library closes at 22:00, and an early route that waits for a tunnel to open.
