"""Build the DSA and LLD roadmap pages from their Markdown sources (exported from the Claude docs).

Same look as the course pages: shared.css + roadmap.css, sticky contents rail, progress bar.
Topic checkboxes and problem statuses are saved in the browser (roadmap.js).
"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT.parent
CSS = (ROOT / "shared.css").read_text() + "\n" + (ROOT / "roadmap.css").read_text()
JS = (ROOT / "roadmap.js").read_text()
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Space+Grotesk:wght@500;600;700&display=swap">'

# The 6-week plans were drawings in the docs; here they are HTML blocks with gates between them.
DSA_PLAN = dict(
    title="Six weeks, three gates: start real interviews after Gate 2",
    sub="About 2 hours of DSA a day; pass each gate before starting the next block",
    cols=True,
    items=[
        ("block", "Weeks 1–2", "Phases 1–4", "Arrays, hashing, windows, binary search, lists, stacks", "63 problems, about 4–5 a day"),
        ("gate", False, "Gate 1:", "2 unseen mediums in 45 min, both pass all tests"),
        ("block", "Weeks 3–4", "Phases 5–7", "Backtracking, trees, BSTs, heaps, intervals, greedy", "49 problems, about 3–4 a day"),
        ("gate", True, "Gate 2:", "1 mock passed (trees, heaps), then start real interviews"),
        ("block", "Weeks 5–6", "Phases 8–10", "Graphs, dynamic programming, tries, bits, LRU/LFU design", "62 problems, about 4–5 a day"),
        ("gate", False, "Gate 3:", "2 mocks passed with 1 on graphs or DP; 80% of rows Solved or better"),
    ],
)
LLD_PLAN = dict(
    title="Six weeks at about an hour a day, with a gate every two weeks",
    sub="Pass each gate before starting the weeks below it",
    cols=False,
    items=[
        ("block", "Week 1", "Phase 1 OOP and Phase 2 SOLID", "Answer every 1.x and 2.x question aloud; refactor one SupplyNote service against SOLID.", "Problems 1–3 (parking lot, tic-tac-toe, vending machine) as class diagrams only."),
        ("block", "Week 2", "Phase 3 modelling and Phase 4 creational + structural patterns", "Diagrams for problems 1–6; code Singleton, Factory, Builder, Adapter and Decorator.", "Code problems 1–3 end to end with a driver."),
        ("gate", False, "Gate 1:", "answer every Phase 1–3 question without notes"),
        ("block", "Week 3", "Phase 4 behavioural patterns", "Code Strategy, Observer, State, Chain of Responsibility and Command on small examples.", "Code problems 4–9 (library management through rate limiter)."),
        ("block", "Week 4", "Phase 5 concurrency", "Producer–consumer, thread-safe LRU, seat lock with expiry, idempotency keys.", "Code problems 10–14 and answer each one's concurrency twist."),
        ("gate", False, "Gate 2:", "eight must-know patterns coded; problems 1–14 at least Coded"),
        ("block", "Week 5", "Phase 6 advanced problems and Phase 7 machine coding", "Two timed 90-minute runs (e.g. BookMyShow, Splitwise); run the minute-85 checklist each time.", "Code problems 15–21."),
        ("block", "Week 6", "Phase 8 expert follow-ups and mock interviews", "Answer the 8.1–8.7 questions on your own designs; problems 22–26 as designs.", "Two mock interviews with a peer; redo the weakest problem from scratch."),
        ("gate", True, "Done:", "18+ problems Mastered and two timed mocks passed"),
    ],
)

PAGES = {
    "dsa": dict(out="dsa-roadmap.html", src="dsa.md", title="DSA Roadmap: Basic to Expert", tag="DSA Roadmap",
                statuses=["Not started", "Solved", "Needed hint", "Revisit", "Mastered"], plan=DSA_PLAN,
                lede="Ten phases from arrays and hashing to graphs, dynamic programming and design-style data structures, with about 175 linked LeetCode problems, a topic checklist per phase, company-wise trends and a 6-week plan with gates.",
                meta=[("Problems", "174 + stretch"), ("Time", "6 weeks, ~2 h a day"), ("Pairs with", "LLD roadmap, system design")]),
    "lld": dict(out="lld-roadmap.html", src="lld.md", title="LLD Roadmap: Basic to Expert", tag="LLD Roadmap",
                statuses=["Not started", "Designed", "Coded", "Mastered"], plan=LLD_PLAN,
                lede="Eight phases from OOP and SOLID through design patterns, concurrency and 26 classic problems to the machine coding round and expert follow-ups, with a question for every subtopic, company-wise trends and a 6-week plan with gates.",
                meta=[("Problems", "26 classic designs"), ("Time", "6 weeks, ~1 h a day"), ("Pairs with", "DSA roadmap, system design")]),
}


# Study pages: the same Markdown, split by difficulty, with notes from roadmaps/<key>-notes and hidden answers.
STUDY = {
    "lld": [
        dict(n=1, out="lld-1-basic.html", tag="Basic", title="LLD Level 1: OOP and SOLID", phases={1, 2},
             lede="Encapsulation, invariants, inheritance vs composition, polymorphism, class relationships and error design, then the five SOLID principles and the supporting ones, each with study notes, must-know nuances and hidden answers in C++.",
             meta=[("Phases", "1 and 2"), ("Time", "about 8 days"), ("Next", "Level 2: Intermediate")]),
        dict(n=2, out="lld-2-intermediate.html", tag="Intermediate", title="LLD Level 2: Modelling and design patterns", phases={3, 4},
             lede="Turning a one-line prompt into requirements, entities, UML, sequence and state diagrams and method signatures, then the creational, structural and behavioural patterns with C++ code and when not to use them.",
             meta=[("Phases", "3 and 4"), ("Time", "about 12 days"), ("Next", "Level 3: Concurrency")]),
        dict(n=3, out="lld-3-concurrency.html", tag="Concurrency", title="LLD Level 3: Concurrency and thread safety", phases={5},
             lede="Races, memory visibility, deadlock, mutexes, read-write and optimistic locking, atomics, blocking queues, thread pools and futures, the classic problems, and the distributed versions: Redis locks, row locks and idempotency keys.",
             meta=[("Phase", "5"), ("Time", "about 6 days"), ("Next", "Level 4: Advanced")]),
        dict(n=4, out="lld-4-advanced.html", tag="Advanced", title="LLD Level 4: The 26 classic problems and machine coding", phases={6, 7},
             lede="Worked solutions for 26 interview problems, from parking lot to order matching, each with requirements, classes, patterns, core C++ code, the concurrency risk and the twist, then how to run a 90-minute machine coding round.",
             meta=[("Phases", "6 and 7"), ("Time", "about 18 days"), ("Next", "Level 5: Expert")]),
        dict(n=5, out="lld-5-expert.html", tag="Expert", title="LLD Level 5: What gets probed after your design works", phases={8},
             lede="Extensibility, aggregates and domain events, persistence and the LLD–HLD boundary, failure handling, testability, security by design and communicating like a senior engineer.",
             meta=[("Phase", "8"), ("Time", "about 6 days"), ("Next", "Mock interviews")]),
    ],
}


# Published Claude artifacts for each page; links use these, and build.py --web maps them back to local files.
ART = {
    "lld-roadmap.html": "https://claude.ai/artifact/N2NVYCQFUwPRkTRrtumVec",
    "lld-1-basic.html": "https://claude.ai/artifact/29F6JVcmbu1BKH1KLeDQSN",
    "lld-2-intermediate.html": "https://claude.ai/artifact/52sWDnqvizV36q7R7uAc7p",
    "lld-3-concurrency.html": "https://claude.ai/artifact/RFFPGmUrkTRC6XbFqDrnGG",
    "lld-4-advanced.html": "https://claude.ai/artifact/NztAWHGkhejQrgCwJAESJq",
    "lld-5-expert.html": "https://claude.ai/artifact/AZ3JzVM4n7qD9i3aTGbiCA",
}


def to_artifacts(page):
    for local, url in ART.items():
        page = page.replace(f'href="{local}"', f'href="{url}"')
    return page


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40]


def inline(s):
    s = re.sub(r"\\([\\`*_{}\[\]()#+\-.!~|>])", r"\1", s).replace("&#91;", "[")
    codes = []
    s = re.sub(r"`([^`]+)`", lambda m: codes.append(m.group(1)) or f"\x00{len(codes) - 1}\x00", s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener">{m.group(1)}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", s)
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{html.escape(codes[int(m.group(1))])}</code>", s)


def frag(t):
    """Notes fragment: HTML with ```fenced``` code (escaped here) and `inline code`."""
    parts = re.split(r"^```(\w*)\n(.*?)^```[ \t]*$", t, flags=re.M | re.S)
    out = []
    for i in range(0, len(parts), 3):
        out.append(re.sub(r"`([^`\n]+)`", lambda m: f"<code>{html.escape(m.group(1), quote=False)}</code>", parts[i]))
        if i + 1 < len(parts):
            lang, code = parts[i + 1], parts[i + 2].rstrip()
            if lang == "mermaid":
                out.append(f'<pre class="mermaid">{html.escape(code, quote=False)}</pre>')
            else:
                out.append(f"<pre><code>{html.escape(code, quote=False)}</code></pre>")
    return "".join(out).strip()


def load_notes(key):
    """roadmaps/<key>-notes/*.html: '@@ <id>' starts a topic; '--' lines split theory from answers, in question order."""
    notes = {}
    d = ROOT / "roadmaps" / f"{key}-notes"
    for f in sorted(d.glob("*.html")) if d.exists() else []:
        parts = re.split(r"^@@ (\S+)[^\n]*\n", f.read_text(), flags=re.M)
        for j in range(1, len(parts), 2):
            chunks = re.split(r"^--[ \t]*$", parts[j + 1], flags=re.M)
            notes[parts[j]] = [frag(c) for c in chunks]
    return notes


def answer(a):
    return f'<details class="ans"><summary>Answer</summary><div class="a">{a}</div></details>' if a else ""


def toc_label(h):
    h = re.sub(r"\\", "", h)
    m = re.match(r"Phase (\d+)\s+—\s+(.*?)(?:\s*\(.*)?$", h)
    if m:
        name = m.group(2).split(":")[0]
        return f"Phase {m.group(1)} · {name}"
    return h


def plan_html(p):
    rows = []
    for it in p["items"]:
        if it[0] == "block":
            _, wk, name, d, q = it
            rows.append(f'<div class="pb"><span class="wk">{wk}</span><strong>{html.escape(name)}</strong><span class="d">{html.escape(d)}</span><span class="q">{html.escape(q)}</span></div>')
        else:
            _, main, name, text = it
            rows.append(f'<div class="gate{" main" if main else ""}"><span><b>{name}</b> {html.escape(text)}</span></div>')
    if p["cols"]:  # blocks side by side, each gate under its block
        cells = [rows[i] + rows[i + 1] for i in range(0, len(rows), 2)]
        body = "".join(f'<div style="display:grid;gap:0.6rem;align-content:start">{c}</div>' for c in cells)
        grid = f'<div class="plan-blocks cols">{body}</div>'
    else:
        grid = f'<div class="plan-blocks">{"".join(rows)}</div>'
    return f'<figure class="plan" style="margin-inline:0"><p class="plan-title">{p["title"]}</p><p class="plan-sub">{p["sub"]}</p>{grid}</figure>'


class Sink(list):
    """A list that drops appends while .on is False (sections not on this page)."""
    on = True

    def append(self, x):
        if self.on:
            super().append(x)


def convert(md, cfg, key, phases=None, study=False):
    """phases: Phase numbers to keep (None keeps every section). study: attach notes and answers."""
    lines = md.splitlines()
    out, toc = Sink(), Sink()
    n = 0
    sec_id = None
    ids = {"cb": 0, "st": 0}
    i = 0
    open_sec = False
    group_done = set()
    notes = load_notes(key) if study else {}
    topic, queue, in_tq = None, [], False

    def next_answer():
        return answer(queue.pop(0)) if queue else ""

    def group_for(h):
        if h.startswith("Phase"):
            return "Phases"
        if h.startswith("How to use"):
            return "Start here"
        return "Plan and trends"

    while i < len(lines):
        ln = lines[i]
        if ln.startswith("# ") or (i < 4 and "·" in ln and "@" in ln):
            i += 1
            continue
        if ln.startswith("## "):
            h = ln[3:].strip()
            g = group_for(h)
            if open_sec:
                out.append("</section>")
            pm = re.match(r"Phase (\d+)", h)
            out.on = toc.on = phases is None or (pm is not None and int(pm.group(1)) in phases)
            open_sec = out.on
            if not out.on:
                i += 1
                continue
            if g not in group_done:
                group_done.add(g)
                out.append(f'<div class="part-label">{g}</div>')
                toc.append(f'<li class="grp">{g}</li>')
            n += 1
            sec_id = slug(toc_label(h))
            lab = toc_label(h)
            toc.append(f'<li><a href="#{sec_id}" data-sec="{sec_id}"><span class="n">{n:02d}</span><span>{html.escape(lab)}</span></a></li>')
            out.append(f'<section id="{sec_id}" data-toc="{html.escape(lab)}"><h2><span class="num">§{n:02d}</span>{inline(h)}</h2>')
            if pm and not study and key in STUDY:
                lv = next(l for l in STUDY[key] if int(pm.group(1)) in l["phases"])
                out.append(f'<p class="study-link"><a href="{lv["out"]}">Study notes, answers and worked solutions: Level {lv["n"]} · {lv["tag"]} →</a></p>')
            topic, queue, in_tq = None, [], False
            i += 1
            continue
        if ln.startswith("### "):
            h3 = ln[4:].strip()
            m = re.match(r"(\d+\.\d+) ", h3)
            if study and m:
                tid = "t" + m.group(1).replace(".", "-")
                out.append(f'<h3 id="{tid}">{inline(h3)}</h3>')
                toc.append(f'<li class="sub"><a href="#{tid}">{inline(h3)}</a></li>')
            else:
                out.append(f"<h3>{inline(h3)}</h3>")
            topic, queue, in_tq = (m.group(1) if m else None), [], False
            if topic in notes:
                theory, *queue = notes[topic]
                out.append(f'<div class="notes">{theory}</div><h4 class="sub">Check yourself</h4>')
            i += 1
            continue
        if ln.strip() == "Topic questions:":
            in_tq = True
        if re.fullmatch(r"\*\*[^*]+\*\*", ln.strip()) or ln.strip() == "Topic questions:":
            out.append(f'<h4 class="sub">{inline(ln.strip().strip("*").rstrip(":"))}</h4>')
            i += 1
            continue
        if "embedded content" in ln:
            out.append(plan_html(cfg["plan"]))
            i += 1
            continue
        if ln.startswith("- [ ] ") or ln.startswith("- [x] "):
            items = []
            while i < len(lines) and re.match(r"- \[[ x]\] ", lines[i]):
                ids["cb"] += 1
                cid = f"{key}-t{ids['cb']}"
                a = next_answer() if "— Q:" in lines[i] else ""
                items.append(f'<li><input type="checkbox" id="{cid}"><div class="ci"><label for="{cid}">{inline(lines[i][6:])}</label>{a}</div></li>')
                i += 1
            out.append('<ul class="checks">' + "".join(items) + "</ul>")
            continue
        if re.match(r"(- |\d+\. )", ln):
            ordered = bool(re.match(r"\d+\. ", ln))
            items = []
            while i < len(lines) and re.match(r"(- |\d+\. )", lines[i]):
                a = next_answer() if (in_tq and ordered) else ""
                items.append("<li>" + inline(re.sub(r"^(- |\d+\. )", "", lines[i])) + a + "</li>")
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[2:]]
            st = head.index("Status") if "Status" in head else -1
            if st >= 0:  # status column moves to the end as a picker
                order = [j for j in range(len(head)) if j != st] + [st]
            else:
                order = list(range(len(head)))
            th = "".join(f"<th>{inline(head[j])}</th>" for j in order)
            trs = []
            for r in body:
                tds = []
                for j in order:
                    c = r[j] if j < len(r) else ""
                    if j == st:
                        ids["st"] += 1
                        sid = f"{key}-p{ids['st']}"
                        opts = "".join(f"<option>{o}</option>" for o in cfg["statuses"])
                        prob = re.sub(r"<[^>]+>", "", inline(r[order[1]] if len(order) > 1 else ""))
                        tds.append(f'<td class="st"><select class="status" id="{sid}" aria-label="Status: {html.escape(prob, quote=True)}">{opts}</select></td>')
                    elif head[j] in ("#",):
                        tds.append(f'<td class="num">{inline(c)}</td>')
                    else:
                        tds.append(f"<td>{inline(c)}</td>")
                trs.append("<tr>" + "".join(tds) + "</tr>")
            out.append(f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>')
            if "Twist question to answer" in head and "P1" in notes:
                out.append('<h3>Worked solutions</h3><p>Design it yourself first, then open a solution to check your requirements, classes, patterns, core code and the twist.</p>')
                pi = head.index("Problem")
                for r in body:
                    pid = "P" + r[head.index("#")]
                    if pid in notes:
                        out.append(f'<details class="q sol" id="sol-{pid[1:]}"><summary><span class="pn">{pid[1:]}</span> {inline(r[pi])}</summary><div class="a">{"".join(notes[pid])}</div></details>')
            continue
        if ln.strip():
            out.append(f"<p>{inline(ln.strip())}</p>")
        i += 1
    if open_sec:
        out.append("</section>")
    return "\n".join(out), "".join(toc), n, ids


def levels_nav(key):
    """Overview page: links to the study pages, in order."""
    if key not in STUDY:
        return ""
    links = "".join(f'<a href="{l["out"]}"><span class="n">{l["n"]}</span>{l["tag"]}</a>' for l in STUDY[key])
    return f'<p class="levels-lead">Study notes, C++ code and hidden answers, by level:</p><nav class="levels" aria-label="Study levels">{links}</nav>'


def build(key):
    cfg = PAGES[key]
    md = (ROOT / "roadmaps" / cfg["src"]).read_text()
    body, toc, n, ids = convert(md, cfg, key)
    total = ids["cb"] + ids["st"]
    meta = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in cfg["meta"])
    page = f"""<title>{cfg['title']}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="roadmap-store" content="{cfg['title']}">
{FONTS}
<style>{CSS}</style>
<header class="masthead">
  <div class="crumbs"><span>System Design Course</span><span class="lvl">Companion roadmap</span><span>{cfg['tag']}</span></div>
  <h1>{cfg['title']}</h1>
  <p class="lede">{cfg['lede']}</p>
  <dl class="meta-row">{meta}<div><dt>Sections</dt><dd>{n}</dd></div></dl>
  {levels_nav(key)}
  <div class="progress"><div class="bar"><i id="pbar"></i></div><span id="ptext">0 of {total} topics and problems done</span></div>
</header>
<div class="layout">
  <nav class="toc" aria-label="Contents"><details open id="toc-details"><summary>Contents</summary><ol>{toc}</ol></details></nav>
  <article>
{body}
  </article>
</div>
<footer class="foot">System Design Course · {cfg['tag']} · Tick topics and set each problem's status as you go; progress is saved in this browser only.</footer>
<script>{JS}</script>
"""
    (OUT / cfg["out"]).write_text(to_artifacts(page))
    print(cfg["out"], n, "sections,", ids["cb"], "checkboxes,", ids["st"], "problems,", len(page) // 1024, "KB")


def build_study(key):
    cfg, levels = PAGES[key], STUDY[key]
    md = (ROOT / "roadmaps" / cfg["src"]).read_text()
    for idx, lv in enumerate(levels):
        body, toc, n, _ = convert(md, cfg, key, phases=lv["phases"], study=True)
        total = body.count('type="checkbox"') + body.count('class="status"')
        meta = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in lv["meta"])
        steps = "".join(
            f'<a href="{l["out"]}"{" aria-current=page" if l is lv else ""}><span class="n">{l["n"]}</span>{l["tag"]}</a>' for l in levels)
        prev = f'<a href="{levels[idx - 1]["out"]}">← Level {levels[idx - 1]["n"]}: {levels[idx - 1]["tag"]}</a>' if idx else f'<a href="{cfg["out"]}">← Roadmap overview</a>'
        nxt = f'<a href="{levels[idx + 1]["out"]}">Level {levels[idx + 1]["n"]}: {levels[idx + 1]["tag"]} →</a>' if idx + 1 < len(levels) else f'<a href="{cfg["out"]}">Roadmap overview →</a>'
        page = f"""<title>{lv['title']}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="roadmap-store" content="{cfg['title']}">
{FONTS}
<style>{CSS}</style>
<header class="masthead">
  <div class="crumbs"><span>System Design Course</span><a href="{cfg['out']}">{cfg['tag']}</a><span class="lvl">Level {lv['n']} of {len(levels)}</span><span>{lv['tag']}</span></div>
  <h1>{lv['title']}</h1>
  <p class="lede">{lv['lede']}</p>
  <nav class="levels" aria-label="LLD levels">{steps}</nav>
  <dl class="meta-row">{meta}<div><dt>Sections</dt><dd>{n}</dd></div></dl>
  <div class="progress"><div class="bar"><i id="pbar"></i></div><span id="ptext">0 of {total} topics and problems done</span></div>
</header>
<div class="layout">
  <nav class="toc" aria-label="Contents"><details open id="toc-details"><summary>Contents</summary><ol>{toc}</ol></details></nav>
  <article>
<div class="callout tip"><span class="lbl">How to study this page</span><p>Read a topic's notes, then answer every question under <b>Check yourself</b> out loud or on paper before opening its <b>Answer</b>. Tick a subtopic only when you got it without peeking. Ticks are shared with the roadmap overview.</p></div>
{body}
<nav class="pager">{prev}{nxt}</nav>
  </article>
</div>
<footer class="foot">System Design Course · {cfg['tag']} · Level {lv['n']} of {len(levels)} · Progress is saved in this browser only.</footer>
<script>{JS}</script>
"""
        (OUT / lv["out"]).write_text(to_artifacts(page))
        print(lv["out"], n, "sections,", total, "items,", len(page) // 1024, "KB")


if __name__ == "__main__":
    for k in PAGES:
        build(k)
    for k in STUDY:
        build_study(k)
