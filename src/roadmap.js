(function () {
  // Saves ticked topics and problem statuses in this browser; drives the progress bar and TOC ticks.
  var store = document.querySelector('meta[name="roadmap-store"]');
  var KEY = "sd-roadmap:" + (store ? store.content : document.title);
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { state = {}; }
  var save = function () { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} };
  var GOOD = { "Solved": 1, "Mastered": 1, "Coded": 1 };
  var WARN = { "Needed hint": 1, "Revisit": 1, "Designed": 1 };
  var boxes = Array.prototype.slice.call(document.querySelectorAll("ul.checks input"));
  var sels = Array.prototype.slice.call(document.querySelectorAll("select.status"));
  function isDone(el) { return el.tagName === "SELECT" ? !!GOOD[el.value] : el.checked; }
  function paint(sel) {
    sel.dataset.v = GOOD[sel.value] ? "good" : (WARN[sel.value] ? "warn" : "");
    var tr = sel.closest("tr"); if (tr) tr.classList.toggle("row-done", !!GOOD[sel.value]);
  }
  function render() {
    var all = boxes.concat(sels), done = 0;
    all.forEach(function (el) { if (isDone(el)) done++; });
    var pct = all.length ? Math.round(done / all.length * 100) : 0;
    document.getElementById("pbar").style.width = pct + "%";
    document.getElementById("ptext").textContent = done + " of " + all.length + " topics and problems done";
    document.querySelectorAll("article > section[id]").forEach(function (s) {
      var items = s.querySelectorAll("ul.checks input, select.status"), n = 0;
      items.forEach(function (el) { if (isDone(el)) n++; });
      var link = document.querySelector('.toc a[data-sec="' + s.id + '"]');
      if (link) link.classList.toggle("done", items.length > 0 && n === items.length);
    });
  }
  boxes.forEach(function (b) {
    b.checked = !!state[b.id];
    b.addEventListener("change", function () { state[b.id] = b.checked; save(); render(); });
  });
  sels.forEach(function (s) {
    if (state[s.id]) s.value = state[s.id];
    paint(s);
    s.addEventListener("change", function () { state[s.id] = s.value; save(); paint(s); render(); });
  });
  render();
  if (window.matchMedia("(max-width: 900px)").matches) { var d = document.getElementById("toc-details"); if (d) d.open = false; }
  var links = {};
  document.querySelectorAll(".toc a[data-sec]").forEach(function (a) { links[a.dataset.sec] = a; });
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          Object.keys(links).forEach(function (k) { links[k].classList.remove("active"); });
          var l = links[e.target.id]; if (l) l.classList.add("active");
        }
      });
    }, { rootMargin: "-10% 0px -80% 0px" });
    document.querySelectorAll("article > section[id]").forEach(function (s) { io.observe(s); });
  }
})();
