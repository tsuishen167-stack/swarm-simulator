# Swarm Simulator

A tiny simulation of a swarm search: 100 agents look for one hidden target
in a field of 10,000 locations, for up to 100 rounds.

It asks one question:

> How much intelligence comes from the individual,
> and how much comes from the network connecting individuals?

## How to run

```
python3 swarm_simulator.py
```

No external packages needed.

## The two modes

At the top of `swarm_simulator.py`, one setting changes everything:

```python
SHARED_MAP = True
```

- **`SHARED_MAP = False`** — each agent searches alone. Agents do not learn
  from each other, so two agents can check the same cell. Wasted work.
- **`SHARED_MAP = True`** — the swarm shares one map. A cell checked by one
  agent is never checked again. No wasted work.

## What happened in testing (30 runs of each mode)

| Mode | Target found | Average operations |
|---|---|---|
| No sharing | 19 / 30 | ~5,800 |
| Shared map | 30 / 30 | ~5,600 |

Same agents. Same speed. The network did not make any single agent smarter.

**It made failure impossible.**

With a shared map, 100 agents × 100 rounds = 10,000 operations cover the
whole field exactly once, so the target is always found. Without sharing,
about 37% of the work is repeated on cells already checked — and the target
is missed about 1 time in 3.

## The lesson

The individual searches. The network guarantees.

## License

MIT
