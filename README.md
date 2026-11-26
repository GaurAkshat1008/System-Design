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

## Layout

- `docs/` — the site served by GitHub Pages.
- `src/` — page content (`levelN.html`), shared CSS/JS and `build.py`.
- Root `*.html` — the versions published as Claude artifacts.

## Rebuild

```bash
python3 src/build.py --web
```
