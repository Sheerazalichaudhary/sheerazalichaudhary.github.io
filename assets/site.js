(function () {
  'use strict';

  // number count-up inside a revealed element
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function countUp(root) {
    if (still) return;
    root.querySelectorAll('[data-to]').forEach(function (n) {
      var to = parseFloat(n.dataset.to), suf = n.dataset.suf || '', t0 = null;
      function tick(t) {
        if (t0 === null) t0 = t;
        var k = Math.min((t - t0) / 1400, 1), v = Math.round(to * (1 - Math.pow(1 - k, 3)));
        n.textContent = v + (k === 1 ? suf : '');
        if (k < 1) requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    });
  }

  // reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); countUp(e.target); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // archive: filter chips + lightbox
  var grid = document.querySelector('[data-gallery]');
  if (!grid) return;
  var pins = Array.prototype.slice.call(grid.querySelectorAll('.pin'));
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
  var count = document.querySelector('[data-count]');

  function apply(f) {
    var shown = 0;
    pins.forEach(function (p) {
      var ok = f === 'all' || (' ' + p.dataset.cat + ' ').indexOf(' ' + f + ' ') > -1;
      p.hidden = !ok;
      if (ok) shown++;
    });
    chips.forEach(function (c) { c.setAttribute('aria-pressed', String(c.dataset.filter === f)); });
    if (count) count.textContent = shown;
    try { history.replaceState(null, '', f === 'all' ? location.pathname : '?f=' + f); } catch (e) {}
  }
  chips.forEach(function (c) { c.addEventListener('click', function () { apply(c.dataset.filter); }); });
  var want = new URLSearchParams(location.search).get('f');
  apply(want && chips.some(function (c) { return c.dataset.filter === want; }) ? want : 'all');

  var lb = document.querySelector('.lb');
  var lbImg = lb.querySelector('img');
  var lbCap = lb.querySelector('figcaption');
  var cur = -1;
  function visible() { return pins.filter(function (p) { return !p.hidden; }); }
  function open(p) {
    var list = visible();
    cur = list.indexOf(p);
    lbImg.src = p.dataset.full;
    lbImg.alt = p.dataset.title;
    lbCap.textContent = p.dataset.title + ' · ' + p.dataset.sub;
    lb.classList.add('on');
    document.body.style.overflow = 'hidden';
    lb.querySelector('.x').focus();
  }
  function close() { lb.classList.remove('on'); document.body.style.overflow = ''; lbImg.removeAttribute('src'); }
  function step(d) {
    var list = visible();
    if (!list.length) return;
    cur = (cur + d + list.length) % list.length;
    open(list[cur]);
  }
  pins.forEach(function (p) { p.addEventListener('click', function () { open(p); }); });
  lb.querySelector('.x').addEventListener('click', close);
  lb.querySelector('.p').addEventListener('click', function () { step(-1); });
  lb.querySelector('.n').addEventListener('click', function () { step(1); });
  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
  document.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('on')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') step(-1);
    if (e.key === 'ArrowRight') step(1);
  });
})();
