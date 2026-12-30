# Decisions

| Decision | Why | Alternative | Trade-off |
|---|---|---|---|
| Command line, no frontend | Focus on the AI components | Web app | Less visual |
| JSON input | Easy to read and edit | SQLite | No querying |
| Backtracking with MRV and forward checking | Finds a solution or proves none exists | Greedy | Can be exponential on large data |
| Penalty weights: avoided slot 3, repeated course 2, gap 1 | Ranks teacher preference highest | Equal weights | Weights are a judgement |
| Hill climbing after CSP | Simple to explain | OR-Tools only | Local optimum |
| A* for repair, cost = classes moved | Limits disruption | Rebuild from scratch | Penalty can rise |
| MRV and forward checking inside A* | Plain A* hung when R1 closed | Tie-breaking only | More work per state |
| OR-Tools CP-SAT | Comparison solver that optimises the penalty | None | Extra dependency, harder to explain |
