/* ============================================================
   Sheraz Ali — Portfolio
   Shared behaviour: app bar, mobile nav, scroll reveal,
   gallery filter, lightbox, back-to-top.

   Every block guards for missing elements so the same file can
   be loaded by any page.
   ============================================================ */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ── EASED SCROLLING ─────────────────────────────────────────
     Gives the wheel a little weight: the page glides to where you
     pointed it instead of snapping there.

     EASE is the only dial. Lower = more lag and a longer glide,
     higher = snappier. 1 would disable the effect entirely.
        0.06  very heavy, almost floaty
        0.11  current — noticeable glide, still responsive
        0.20  subtle

     Set SMOOTH to false to turn the whole thing off.

     Deliberately conservative:
       • It animates the REAL scroll position, so the sticky header,
         the scroll reveals and anchor offsets all keep working.
         (Transform-based fake scrolling breaks all three.)
       • Off for prefers-reduced-motion, and off on touch devices —
         phones already have momentum scrolling and hijacking it
         feels wrong.
       • Keyboard scrolling (Space, PageDown, Home, End, arrows) is
         left completely native. Never take those from a user.
       • Ctrl/⌘+wheel is left alone so browser zoom still works.
       • Skips while the lightbox has the page locked.
  ─────────────────────────────────────────────────────────────── */
  var SMOOTH = true;
  var EASE = 0.11;

  var eased = null;
  var canSmooth = SMOOTH && !reduceMotion &&
                  !window.matchMedia('(hover: none), (pointer: coarse)').matches;

  if (canSmooth) {
    eased = (function () {
      var target = window.scrollY;
      var current = target;
      var running = false;

      // Our per-frame scrollTo must be instant, or the CSS smooth value would
      // fight the animation. Anchor clicks are eased by hand below instead.
      var htmlEl = document.documentElement;
      htmlEl.style.scrollBehavior = 'auto';

      var limit = function () {
        return Math.max(0, htmlEl.scrollHeight - window.innerHeight);
      };
      var clamp = function (v) { return Math.max(0, Math.min(v, limit())); };

      var frame = function () {
        current += (target - current) * EASE;
        if (Math.abs(target - current) < 0.4) {
          current = target;
          running = false;
          window.scrollTo(0, current);
          return;
        }
        window.scrollTo(0, current);
        requestAnimationFrame(frame);
      };

      var start = function () {
        if (running) return;
        running = true;
        requestAnimationFrame(frame);
      };

      var locked = function () { return document.body.style.overflow === 'hidden'; };

      var lineHeight = 16;
      window.addEventListener('wheel', function (e) {
        if (e.ctrlKey || e.metaKey) return;              // browser zoom
        if (locked()) return;                            // lightbox is open
        if (e.target.closest && e.target.closest('[data-native-scroll]')) return;

        var d = e.deltaY;
        if (e.deltaMode === 1) d *= lineHeight;          // DOM_DELTA_LINE
        else if (e.deltaMode === 2) d *= window.innerHeight;  // DOM_DELTA_PAGE

        e.preventDefault();
        target = clamp(target + d);
        start();
      }, { passive: false });

      // Anything else that scrolls — keyboard, a focus jump, the browser
      // restoring position — resyncs us so the next wheel tick starts from
      // where the page actually is.
      window.addEventListener('scroll', function () {
        if (!running) { target = current = window.scrollY; }
      }, { passive: true });

      window.addEventListener('resize', function () {
        target = clamp(target);
      }, { passive: true });

      return {
        to: function (y) { target = clamp(y); start(); },
        active: function () { return true; }
      };
    })();

    // Same-page anchor links: ease to the target instead of jumping, keeping
    // the app bar's height clear of the heading.
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]');
      if (!a) return;
      var id = a.getAttribute('href');
      if (!id || id === '#') return;
      var el = document.getElementById(id.slice(1));
      if (!el) return;
      e.preventDefault();
      var bar = parseInt(getComputedStyle(document.documentElement)
                  .getPropertyValue('--bar-h'), 10) || 64;
      eased.to(el.getBoundingClientRect().top + window.scrollY - bar - 16);
      if (history.pushState) history.pushState(null, '', id);
    });
  }

  /* ── APP BAR: border appears once scrolled ───────────────── */
  var appbar = document.querySelector('.appbar');
  if (appbar) {
    var onScrollBar = function () {
      appbar.classList.toggle('is-scrolled', window.scrollY > 8);
    };
    onScrollBar();
    window.addEventListener('scroll', onScrollBar, { passive: true });
  }

  /* ── MOBILE NAV ──────────────────────────────────────────── */
  var navToggle = document.querySelector('[data-nav-toggle]');
  var navPanel  = document.getElementById('nav-panel');
  if (navToggle && navPanel) {
    var setNav = function (open) {
      navPanel.classList.toggle('is-open', open);
      navToggle.setAttribute('aria-expanded', String(open));
      // Swap the sprite reference rather than icon-font text.
      var use = navToggle.querySelector('use');
      if (use) use.setAttribute('href', open ? '#i-close' : '#i-menu');
    };
    navToggle.addEventListener('click', function () {
      setNav(navPanel.classList.contains('is-open') === false);
    });
    navPanel.addEventListener('click', function (e) {
      if (e.target.closest('a')) setNav(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && navPanel.classList.contains('is-open')) {
        setNav(false);
        navToggle.focus();
      }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 860) setNav(false);
    });
  }

  /* ── SCROLL REVEAL ───────────────────────────────────────── */
  var revealables = document.querySelectorAll('.reveal');
  if (revealables.length) {
    if (reduceMotion || !('IntersectionObserver' in window)) {
      revealables.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add('is-in');
          io.unobserve(entry.target);
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      revealables.forEach(function (el, i) {
        // Stagger siblings gently rather than by document order.
        el.style.transitionDelay = (Math.min(i % 6, 5) * 55) + 'ms';
        io.observe(el);
      });
    }
  }

  /* ── BACK TO TOP ─────────────────────────────────────────── */
  var fab = document.querySelector('[data-back-to-top]');
  if (fab) {
    var onScrollFab = function () {
      fab.classList.toggle('is-visible', window.scrollY > 480);
    };
    onScrollFab();
    window.addEventListener('scroll', onScrollFab, { passive: true });
    fab.addEventListener('click', function () {
      // Route through the eased scroller when it's running, so the button uses
      // the same motion as the wheel rather than a second, different animation.
      if (eased) { eased.to(0); return; }
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
    });
  }

  /* ── GALLERY: FILTER + LIGHTBOX ──────────────────────────── */
  var gallery = document.querySelector('[data-gallery]');
  if (!gallery) return;

  var tiles   = Array.prototype.slice.call(gallery.querySelectorAll('[data-cat]'));
  var chips   = Array.prototype.slice.call(document.querySelectorAll('[data-filter]'));
  var countEl = document.querySelector('[data-count]');

  var visible = function () {
    return tiles.filter(function (t) { return t.hidden === false; });
  };

  /* Filter — also collapses a format group once all its tiles are hidden,
     so an empty heading never lingers. */
  var groups = Array.prototype.slice.call(gallery.querySelectorAll('.gal-group'));

  var hasTag = function (el, tag) {
    return (' ' + (el.dataset.cat || '') + ' ').indexOf(' ' + tag + ' ') > -1;
  };

  var applyFilter = function (cat) {
    tiles.forEach(function (t) {
      // A live tile whose poster failed to load stays hidden whatever the
      // filter says — otherwise switching filters would resurrect an empty box.
      if (t.dataset.unavailable) { t.hidden = true; return; }
      // A piece can sit under several categories, so match a token, not the
      // whole attribute.
      t.hidden = !(cat === 'all' || hasTag(t, cat));
    });
    groups.forEach(function (g) {
      var any = Array.prototype.some.call(
        g.querySelectorAll('[data-cat]'),
        function (t) { return t.hidden === false; }
      );
      g.hidden = !any;
    });
    chips.forEach(function (c) {
      c.setAttribute('aria-pressed', String(c.dataset.filter === cat));
    });
    if (countEl) countEl.textContent = String(visible().length);
  };

  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      applyFilter(chip.dataset.filter);
      history.replaceState(null, '',
        chip.dataset.filter === 'all' ? location.pathname
                                      : '#' + chip.dataset.filter);
      // Keep the active chip in view in the scrolling bar.
      if (chip.scrollIntoView) {
        chip.scrollIntoView({ block: 'nearest', inline: 'nearest' });
      }
    });
  });

  /* index.html#thumbnails opens with that category already selected, so a
     category can be linked or bookmarked directly. */
  var fromHash = function () {
    var want = (location.hash || '').replace('#', '');
    if (!want) return;
    if (!chips.some(function (c) { return c.dataset.filter === want; })) return;
    applyFilter(want);
  };
  fromHash();
  window.addEventListener('hashchange', fromHash);

  var refreshCount = function () {
    if (countEl) countEl.textContent = String(visible().length);
  };
  refreshCount();

  /* ── LIVE POSTERS ─────────────────────────────────────────
     Tiles created from an Instagram link alone (no local artwork) carry
     data-ig. Meta's oEmbed endpoint has been tokenless since June 2026, so the
     poster can be fetched straight from it and dropped into our own 4:5 tile —
     no iframe, fully styled.

     Meta's terms don't permit caching their image, and require crediting the
     author and Instagram when showing only the thumbnail; the credit line and
     the "View on Instagram" button in the preview cover that.

     If the fetch fails for any reason (endpoint locked again, CORS, offline,
     deleted post) the tile removes itself from the gallery rather than showing
     a broken box, the count adjusts, and the console says which link failed.
  ─────────────────────────────────────────────────────────── */
  var liveTiles = tiles.filter(function (t) { return t.dataset.ig; });

  if (liveTiles.length && typeof fetch === 'function') {
    liveTiles.forEach(function (t) {
      var link = t.dataset.ig;
      var api = 'https://graph.facebook.com/v23.0/instagram_oembed'
              + '?omitscript=true&fields=thumbnail_url,author_name'
              + '&url=' + encodeURIComponent(link);

      var drop = function (why) {
        t.dataset.unavailable = '1';
        t.hidden = true;
        refreshCount();
        // Collapse the group if this emptied it.
        groups.forEach(function (g) {
          if (!g.contains(t)) return;
          var any = Array.prototype.some.call(
            g.querySelectorAll('[data-cat]'),
            function (x) { return x.hidden === false; }
          );
          g.hidden = !any;
        });
        console.warn('[portfolio] could not load the poster for ' + link
                     + ' (' + why + '). The tile was hidden. To pin it '
                     + 'permanently, save the artwork in the site folder and '
                     + 'add src=... to that entry in content.py.');
      };

      fetch(api, { mode: 'cors', credentials: 'omit' })
        .then(function (r) {
          if (!r.ok) throw new Error('HTTP ' + r.status);
          return r.json();
        })
        .then(function (d) {
          if (!d || !d.thumbnail_url) throw new Error('no thumbnail_url');
          var img = t.querySelector('img');
          img.addEventListener('error', function () { drop('image blocked'); });
          img.src = d.thumbnail_url;
          t.classList.add('is-loaded');
          var credit = t.querySelector('[data-ig-credit]');
          if (credit) {
            credit.textContent = (d.author_name ? '@' + d.author_name + ' · ' : '')
                                 + 'Instagram';
          }
        })
        .catch(function (e) { drop(e.message || 'fetch failed'); });
    });
  } else if (liveTiles.length) {
    liveTiles.forEach(function (t) { t.dataset.unavailable = '1'; t.hidden = true; });
    refreshCount();
  }

  /* Lightbox */
  var lb = document.getElementById('lightbox');
  if (!lb) return;

  var lbImg    = lb.querySelector('[data-lb-img]');
  var lbTitle  = lb.querySelector('[data-lb-title]');
  var lbCat    = lb.querySelector('[data-lb-cat]');
  var lbCount  = lb.querySelector('[data-lb-count]');
  var lbLink   = lb.querySelector('[data-lb-link]');
  var lbPrev   = lb.querySelector('[data-lb-prev]');
  var lbNext   = lb.querySelector('[data-lb-next]');
  var lbClose  = lb.querySelector('[data-lb-close]');
  var lastFocus = null;
  var index = 0;

  var render = function () {
    var list = visible();
    if (!list.length) return;
    index = (index + list.length) % list.length;
    var tile = list[index];
    var img  = tile.querySelector('img');

    /* A carousel opens as one continuous scroll of all its slides, the way
       Pinterest shows a multi-page pin — no arrow-by-arrow paging. */
    var slides = (tile.dataset.slides || '').split(',').filter(Boolean);
    var fig = lbImg.parentNode;
    fig.classList.toggle('is-scroll', slides.length > 1);

    // Drop any slides left over from the previously opened card.
    Array.prototype.slice.call(fig.querySelectorAll('[data-lb-slide]'))
      .forEach(function (n) { n.remove(); });

    if (slides.length > 1) {
      lbImg.hidden = true;
      slides.forEach(function (src, i) {
        var s = document.createElement('img');
        s.setAttribute('data-lb-slide', '');
        s.src = src;
        s.alt = (tile.dataset.title || '') + ' — slide ' + (i + 1) +
                ' of ' + slides.length;
        s.loading = i < 2 ? 'eager' : 'lazy';
        s.decoding = 'async';
        fig.appendChild(s);
      });
      fig.scrollTop = 0;
    } else {
      lbImg.hidden = false;
      if (img) {
        lbImg.src = tile.dataset.full || img.currentSrc || img.src;
        lbImg.alt = img.alt || '';
      }
    }
    lbTitle.textContent = tile.dataset.title || '';
    lbCat.textContent   = tile.dataset.label || '';
    // For a carousel, the pin position is meaningless — say what's actually in
    // front of the reader instead.
    lbCount.textContent = slides.length > 1
      ? slides.length + ' slides · scroll'
      : (index + 1) + ' / ' + list.length;

    // Outbound link, only for tiles that declare one.
    if (lbLink) {
      var href = tile.dataset.link;
      if (href) {
        lbLink.href = href;
        lbLink.hidden = false;
        var where = tile.dataset.linkLabel || 'the original post';
        lbLink.querySelector('[data-lb-link-text]').textContent = 'View on ' + where;
      } else {
        lbLink.hidden = true;
        lbLink.removeAttribute('href');
      }
    }
  };

  var open = function (tile) {
    var list = visible();
    var i = list.indexOf(tile);
    if (i < 0) return;
    index = i;
    lastFocus = document.activeElement;
    render();
    lb.classList.add('is-open');
    lb.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    lbClose.focus();
  };

  var close = function () {
    lb.classList.remove('is-open');
    lb.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (lastFocus) lastFocus.focus();
  };

  tiles.forEach(function (tile) {
    tile.addEventListener('click', function () { open(tile); });
    tile.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        open(tile);
      }
    });
  });

  lbClose.addEventListener('click', close);
  lbPrev.addEventListener('click', function () { index--; render(); });
  lbNext.addEventListener('click', function () { index++; render(); });
  lb.addEventListener('click', function (e) {
    if (e.target === lb) close();
  });

  document.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('is-open')) return;
    if (e.key === 'Escape')     { close(); }
    if (e.key === 'ArrowLeft')  { index--; render(); }
    if (e.key === 'ArrowRight') { index++; render(); }
    if (e.key === 'Tab') {
      // Keep focus inside the dialog.
      var f = lb.querySelectorAll('button, [href], [tabindex]:not([tabindex="-1"])');
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
})();
