(function () {
  var EN = document.documentElement.lang === 'en', KEY = 'dm-lernpfade-v1', st = {};
  var X = EN ? {of:' of ', mods:' modules', first:'🌱 first module', paths:' path(es) completed', all:'🌾 all paths', began:'🌱 started', half:'🧭 half a path', done:'🏁 path completed', rst:'Really reset progress?'} : {of:' von ', mods:' Modulen', first:'🌱 erstes Modul', paths:' Pfad(e) abgeschlossen', all:'🌾 alle Pfade', began:'🌱 begonnen', half:'🧭 halber Pfad', done:'🏁 Pfad abgeschlossen', rst:'Fortschritt wirklich zurücksetzen?'};
  try { st = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { st = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  function count(n, total) { var c = 0; for (var k = 1; k <= total; k++) if (st[n + '-' + k]) c++; return c; }
  function bar(el, c, t, txt) { var i = el.querySelector('.lp-bar i'); if (i) i.style.width = (t ? 100 * c / t : 0) + '%'; var s = el.querySelector('.lp-s'); if (s) s.textContent = txt; }
  var NS = {}; document.querySelectorAll('[data-pfad][data-n]').forEach(function (e) { NS[e.dataset.pfad] = +e.dataset.n; });
  function badges(el, list) { if (el) el.innerHTML = list.map(function (b) { return '<span class="lp-badge">' + b + '</span>'; }).join(''); }
  function update() {
    var all = 0, allT = 0, done10 = 0, first = false, list = [];
    document.querySelectorAll('.lp-card').forEach(function (c) { var n = c.dataset.pfad, t = +c.dataset.n, k = count(n, t); all += k; allT += t; if (k) first = true; if (k === t) done10++; bar(c, k, t, k + X.of + t); });
    var tot = document.getElementById('lp-total');
    if (tot) { bar(tot, all, +tot.dataset.total, all + X.of + tot.dataset.total + (EN ? ' modules' : ' Modulen'));
      if (first) list.push(X.first); if (done10) list.push('🏁 ' + done10 + X.paths); if (done10 === 10) list.push(X.all); badges(document.getElementById('lp-badges'), list); }
    var p = document.querySelector('.lp-path');
    if (p) { var n = p.dataset.pfad, t = +p.dataset.n, k = count(n, t), l2 = [];
      bar(p, k, t, k + X.of + t + X.mods); if (k) l2.push(X.began); if (k * 2 >= t && k) l2.push(X.half); if (k === t) l2.push(X.done); badges(p.querySelector('.lp-badges'), l2);
      document.querySelectorAll('.lp-mod').forEach(function (m) { m.classList.toggle('done', !!st[m.dataset.id]); }); }
  }
  document.querySelectorAll('.lp-cb').forEach(function (cb) { cb.checked = !!st[cb.dataset.id]; cb.addEventListener('change', function () { if (cb.checked) st[cb.dataset.id] = 1; else delete st[cb.dataset.id]; save(); update(); }); });
  var r = document.getElementById('lp-reset'); if (r) r.onclick = function () { if (confirm(X.rst)) { st = {}; save(); update(); } };
  update();
})();
