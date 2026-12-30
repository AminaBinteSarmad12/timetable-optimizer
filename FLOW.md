# System flow

```mermaid
flowchart TD
    A[JSON data] --> B[loader]
    B --> C[greedy baseline]
    B --> D[CSP solver]
    D --> E[hill climbing with penalty score]
    B --> F[OR-Tools]
    E --> G[calendar export .ics]
    E --> H{room or teacher unavailable?}
    H -->|yes| I[A* repair]
    I --> J[checker]
    C --> K[experiments and results]
    E --> K
    F --> K
    I --> K
```

1. `loader` reads the JSON and checks ids.
2. A solver produces a timetable.
3. `checker` tests hard rules; `score` measures preferences.
4. On a disruption, `repair` changes the data copy and searches for the fewest moves.
