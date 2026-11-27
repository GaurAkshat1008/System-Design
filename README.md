# System Design Course

A five-level system design course, from fundamentals to expert topics, with 23 worked interview designs.

**Read online:** https://gaurakshat1008.github.io/System-Design/

| Level | Topics | Designs |
|---|---|---|
| 0 · Foundations | Networking, estimation, scaling, load balancing, caching, databases, replication, sharding, CAP, APIs, reliability | — |
| 1 · Beginner | Base62, unique IDs, Redis, object storage, rate-limiting algorithms, storage engines | URL shortener, Pastebin, rate limiter, KV store |
| 2 · Intermediate | Fan-out, WebSockets, queues, idempotency, ordering, Bloom filters, tries, sync | News feed, chat, notifications, crawler, typeahead, Dropbox |
| 3 · Advanced | Video streaming, geospatial indexes, search, transactions, consistent hashing, Kafka internals | YouTube, Uber, search engine, ticket booking, distributed cache, Kafka |
| 4 · Expert | Clocks, OT/CRDTs, Dynamo, Raft, fencing, ledgers, time-series, stream processing, multi-region | Google Docs, distributed DB, payments, lock service, metrics, ad clicks, global system |

## Companion roadmaps

- [DSA roadmap](https://gaurakshat1008.github.io/System-Design/dsa-roadmap.html): 10 phases, 174 linked LeetCode problems, topic checklists, company trends, 6-week plan.
- [LLD roadmap](https://gaurakshat1008.github.io/System-Design/lld-roadmap.html): 8 phases, 26 classic problems, machine coding checklist, company trends, 6-week plan.

Both save ticked topics and problem statuses in your browser. Sources are in `src/roadmaps/*.md` (exported from the Claude docs); rebuild with `python3 src/roadmaps.py`.

## Layout

- `docs/` — the site served by GitHub Pages.
- `src/` — page content (`levelN.html`), shared CSS/JS and `build.py`.
- Root `*.html` — the versions published as Claude artifacts.

## Rebuild

```bash
python3 src/build.py --web
```
