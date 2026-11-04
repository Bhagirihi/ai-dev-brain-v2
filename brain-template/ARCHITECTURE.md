# ARCHITECTURE.md — how it's built

> One page. A mid-level dev's map, not an enterprise blueprint.
> Update it when the shape changes, not every commit.

## System map

_(screens/routes → actions/API → data. ASCII diagram is fine)_

```
[client] → [routes/screens] → [actions/API] → [database/services]
```

## Data model

_(core entities and their relationships — 5–10 lines, not a full schema dump)_

## Key flows

1. _(e.g. lawyer uploads deed → marks fields → generates per buyer)_
2.

## Third-party boundaries

| Service | Used for | What we DON'T trust it with |
|---|---|---|
| | | |

## Auth & roles

_(who can do what — matrix or bullets)_

## Environments

- Local:
- Staging:
- Production: _(deploys: who, how)_
