"""Build the system-design course pages: shared CSS/JS + per-level content -> standalone HTML."""
import re, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT.parent
CSS = (ROOT / "shared.css").read_text()
JS = (ROOT / "shared.js").read_text()

LEVELS = {
    "level0": dict(out="0-foundations.html", title="System Design Foundations", lvl="Level 0 of 4", tag="Foundations",
                   lede="The building blocks every design is made of: networking, estimation, scaling, load balancing, caching, databases, replication, partitioning, consistency, APIs and reliability. Learn these first; every later level assumes them.",
                   meta=[("Prerequisites", "Basic programming, what a server is"), ("Time", "8 to 12 hours"), ("Next", "Level 1: Beginner")]),
    "level1": dict(out="1-beginner.html", title="System Design Beginner", lvl="Level 1 of 4", tag="Beginner",
                   lede="Hashing and encoding, unique ID generation, key-value stores, object storage, expiry, rate-limiting algorithms and storage engines, then four complete designs: URL shortener, Pastebin, rate limiter and a single-node key-value store.",
                   meta=[("Prerequisites", "Level 0"), ("Time", "8 to 10 hours"), ("Next", "Level 2: Intermediate")]),
    "level2": dict(out="2-intermediate.html", title="System Design Intermediate", lvl="Level 2 of 4", tag="Intermediate",
                   lede="Fan-out, real-time connections, message queues, retries and idempotency, ordering, Bloom filters, tries, offline pipelines and file sync, then six designs: news feed, chat, notifications, web crawler, typeahead and file storage.",
                   meta=[("Prerequisites", "Levels 0 and 1"), ("Time", "12 to 15 hours"), ("Next", "Level 3: Advanced")]),
    "level3": dict(out="3-advanced.html", title="System Design Advanced", lvl="Level 3 of 4", tag="Advanced",
                   lede="Video pipelines and CDNs, geospatial indexing, search internals, transactions and concurrency control, consistent hashing and cache internals, and log-based messaging, then six designs: YouTube, Uber, a search engine, ticket booking, a distributed cache and Kafka.",
                   meta=[("Prerequisites", "Levels 0 to 2"), ("Time", "15 to 20 hours"), ("Next", "Level 4: Expert")]),
    "level4": dict(out="4-expert.html", title="System Design Expert", lvl="Level 4 of 4", tag="Expert",
                   lede="Collaborative editing with OT and CRDTs, Dynamo-style databases, ledgers and payments, consensus and coordination, time-series storage, stream processing and multi-region architecture, then seven designs that put them together.",
                   meta=[("Prerequisites", "Levels 0 to 3"), ("Time", "20+ hours"), ("Next", "Practice: mock interviews")]),
}

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Space+Grotesk:wght@500;600;700&display=swap">'


def build(key, cfg):
    src = (ROOT / f"{key}.html").read_text()
    toc, n = [], 0
    tokens = re.split(r'(<div class="part-label">.*?</div>|<section id="[^"]+" data-toc="[^"]+">\s*<h2>)', src, flags=re.S)
    out = []
    for t in tokens:
        m = re.match(r'<div class="part-label">(.*?)</div>', t, re.S)
        s = re.match(r'<section id="([^"]+)" data-toc="([^"]+)">\s*<h2>', t, re.S)
        if m:
            toc.append(f'<li class="grp">{m.group(1)}</li>')
            out.append(t)
        elif s:
            n += 1
            sid, label = s.group(1), s.group(2)
            toc.append(f'<li><a href="#{sid}" data-sec="{sid}"><span class="n">{n:02d}</span><span>{html.escape(label)}</span></a></li>')
            out.append(f'<section id="{sid}" data-toc="{html.escape(label)}"><h2><span class="num">§{n:02d}</span>')
        else:
            out.append(t)
    body = "".join(out)
    # checkbox after each section's h2
    body = re.sub(r'(<section id="([^"]+)"[^>]*><h2>.*?</h2>)',
                  lambda m: m.group(1) + f'\n<label class="done-mark"><input type="checkbox" id="done-{m.group(2)}" data-sec="{m.group(2)}"> Mark as understood</label>',
                  body, flags=re.S)
    meta = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in cfg["meta"])
    page = f"""<title>{cfg['title']}</title>
<meta name="claude:viewport-fit-sides" content="cover">
{FONTS}
<style>{CSS}</style>
<header class="masthead">
  <div class="crumbs"><span>System Design Course</span><span class="lvl">{cfg['lvl']}</span><span>{cfg['tag']}</span></div>
  <h1>{cfg['title']}</h1>
  <p class="lede">{cfg['lede']}</p>
  <dl class="meta-row">{meta}<div><dt>Sections</dt><dd>{n}</dd></div></dl>
  <div class="progress"><div class="bar"><i id="pbar"></i></div><span id="ptext">0 of {n} sections understood</span></div>
</header>
<div class="layout">
  <nav class="toc" aria-label="Contents"><details open id="toc-details"><summary>Contents</summary><ol>{''.join(toc)}</ol></details></nav>
  <article>
{body}
  </article>
</div>
<footer class="foot">System Design Course · {cfg['lvl']} · Tick "Mark as understood" as you go; progress is saved in this browser only.</footer>
<script>{JS}</script>
"""
    (OUT / cfg["out"]).write_text(page)
    print(cfg["out"], n, "sections", len(page) // 1024, "KB")


ARTIFACT_URLS = {
    "https://claude.ai/artifact/1rnfT2r5pHsC5NTcwWNBYi": "0-foundations.html",
    "https://claude.ai/artifact/GNJfAAnLWGUZtY32W9u6dB": "1-beginner.html",
    "https://claude.ai/artifact/LNUTLCdNvASavKFNPV6ykf": "2-intermediate.html",
    "https://claude.ai/artifact/5yUaDmv6eEriJPP7iAEqtp": "3-advanced.html",
    "https://claude.ai/artifact/TxL1fJa826U5NqLjzpcsCh": "4-expert.html",
    "https://claude.ai/artifact/BrAi1qdUY3GJqD974o3eGK": "dsa-roadmap.html",
    "https://claude.ai/artifact/N2NVYCQFUwPRkTRrtumVec": "lld-roadmap.html",
    "https://claude.ai/artifact/29F6JVcmbu1BKH1KLeDQSN": "lld-1-basic.html",
    "https://claude.ai/artifact/52sWDnqvizV36q7R7uAc7p": "lld-2-intermediate.html",
    "https://claude.ai/artifact/RFFPGmUrkTRC6XbFqDrnGG": "lld-3-concurrency.html",
    "https://claude.ai/artifact/NztAWHGkhejQrgCwJAESJq": "lld-4-advanced.html",
    "https://claude.ai/artifact/AZ3JzVM4n7qD9i3aTGbiCA": "lld-5-expert.html",
}

# Claude artifacts add the document skeleton and render mermaid natively; a plain web host does neither.
MERMAID = """<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>
<script>
(function () {
  var dark = document.documentElement.dataset.theme === "dark" ||
    (!document.documentElement.dataset.theme && window.matchMedia("(prefers-color-scheme: dark)").matches);
  mermaid.initialize({ startOnLoad: true, theme: dark ? "dark" : "default", securityLevel: "strict" });
})();
</script>"""


def make_web():
    """Write a GitHub Pages copy of every page into ../docs."""
    docs = OUT / "docs"
    docs.mkdir(exist_ok=True)
    (docs / ".nojekyll").write_text("")
    files = [c["out"] for c in LEVELS.values()] + ["dsa-roadmap.html", "lld-roadmap.html", "index.html"] \
        + sorted(f.name for f in OUT.glob("lld-[0-9]-*.html"))
    for name in files:
        src = OUT / name
        if not src.exists():
            continue
        page = src.read_text()
        for url, local in ARTIFACT_URLS.items():
            page = page.replace(url, local)
        page = page.replace('<span>System Design Course</span>',
                            '<a href="index.html">System Design Course</a>', 1)
        head, sep, rest = page.partition("</style>")
        page = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                + head + sep + "\n</head>\n<body>\n" + rest
                + ("\n" + MERMAID if 'class="mermaid"' in rest else "") + "\n</body>\n</html>\n")
        (docs / name).write_text(page)
        print("docs/" + name)


if __name__ == "__main__":
    import sys
    web = "--web" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    keys = args or [k for k in LEVELS if (ROOT / f"{k}.html").exists()]
    for k in keys:
        build(k, LEVELS[k])
    if web:
        make_web()
