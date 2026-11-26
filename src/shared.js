(function () {
  var KEY = "sd-progress:" + document.title;
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { state = {}; }
  var boxes = Array.prototype.slice.call(document.querySelectorAll(".done-mark input"));
  function render() {
    var done = 0;
    boxes.forEach(function (b) {
      var on = !!state[b.dataset.sec];
      b.checked = on; if (on) done++;
      var link = document.querySelector('.toc a[data-sec="' + b.dataset.sec + '"]');
      if (link) link.classList.toggle("done", on);
    });
    var pct = boxes.length ? Math.round(done / boxes.length * 100) : 0;
    document.getElementById("pbar").style.width = pct + "%";
    document.getElementById("ptext").textContent = done + " of " + boxes.length + " sections understood";
  }
  boxes.forEach(function (b) {
    b.addEventListener("change", function () {
      state[b.dataset.sec] = b.checked;
      try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {}
      render();
    });
  });
  render();
  // collapse contents on small screens
  if (window.matchMedia("(max-width: 900px)").matches) { var d = document.getElementById("toc-details"); if (d) d.open = false; }
  // scroll spy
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
