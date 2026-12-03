/* =========================================================
   Mengze Hong — interactions
   Light, quiet motion. No libraries.
   ========================================================= */
(function () {
  'use strict';

  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(pointer: fine)').matches;

  /* ---------- Theme ---------- */
  var themeBtn = document.getElementById('themeToggle');
  var metaTheme = document.querySelector('meta[name="theme-color"]');
  function setTheme(t) {
    root.setAttribute('data-theme', t);
    try { localStorage.setItem('mh-theme', t); } catch (e) {}
    if (metaTheme) metaTheme.setAttribute('content', t === 'dark' ? '#10151e' : '#f6f8fb');
    if (themeBtn) themeBtn.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
  }
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      setTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
    });
    themeBtn.setAttribute('aria-label', root.getAttribute('data-theme') === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
  }

  /* ---------- Header state ---------- */
  var header = document.getElementById('header');
  var lastScrollY = Math.max(0, window.scrollY);
  var lastScrollAt = performance.now();
  var scrollDirection = 0;
  var scrollTravel = 0;
  var headerFrame = false;
  function showHeader() {
    if (header) header.classList.remove('header-hidden');
    scrollDirection = 0;
    scrollTravel = 0;
  }
  function updateHeader() {
    headerFrame = false;
    if (!header) return;
    var maxY = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
    var y = Math.min(maxY, Math.max(0, window.scrollY));
    var now = performance.now();
    var delta = y - lastScrollY;
    var elapsed = Math.max(16, Math.min(120, now - lastScrollAt));
    header.classList.toggle('scrolled', y > 48);
    var keepVisible = y < 120 || document.body.classList.contains('menu-open') || header.querySelector(':focus-visible');
    if (keepVisible) {
      showHeader();
    } else if (Math.abs(delta) >= 1) {
      var direction = delta > 0 ? 1 : -1;
      if (direction !== scrollDirection || now - lastScrollAt > 240) scrollTravel = 0;
      scrollDirection = direction;
      scrollTravel += Math.abs(delta);
      if (direction < 0 && scrollTravel >= 10) {
        header.classList.remove('header-hidden');
      } else if (direction > 0 && scrollTravel >= 72 && (delta / elapsed > .35 || scrollTravel >= 180)) {
        header.classList.add('header-hidden');
      }
    }
    lastScrollY = y;
    lastScrollAt = now;
  }
  function onScroll() {
    if (!headerFrame) {
      headerFrame = true;
      requestAnimationFrame(updateHeader);
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', function () { showHeader(); onScroll(); });
  if (header) header.addEventListener('focusin', showHeader);
  updateHeader();

  /* ---------- Back to top ---------- */
  document.querySelectorAll('.back-to-top').forEach(function (button) {
    button.addEventListener('click', function () {
      closeMenu();
      showHeader();
      var home = header && header.querySelector('.brand');
      if (home) home.focus({ preventScroll: true });
      window.scrollTo({ top: 0, left: 0, behavior: reduce ? 'auto' : 'smooth' });
    });
  });

  /* ---------- Scroll progress ---------- */
  var progress = document.getElementById('scrollProgress');
  function updateProgress() {
    if (!progress) return;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var ratio = max > 0 ? window.scrollY / max : 0;
    progress.style.transform = 'scaleX(' + Math.min(Math.max(ratio, 0), 1) + ')';
  }
  window.addEventListener('scroll', updateProgress, { passive: true });
  window.addEventListener('resize', updateProgress);
  updateProgress();

  /* ---------- Nav pill ---------- */
  var nav = document.getElementById('nav');
  var pill = document.getElementById('navPill');
  var navLinks = nav ? Array.prototype.slice.call(nav.querySelectorAll('a')) : [];
  var activeLink = null;

  function movePill(link) {
    if (!nav || !pill || !link) return;
    var nr = nav.getBoundingClientRect();
    var lr = link.getBoundingClientRect();
    pill.style.width = lr.width + 'px';
    pill.style.transform = 'translateX(' + (lr.left - nr.left) + 'px)';
    pill.style.opacity = '1';
  }
  function setActive(link, move) {
    if (!link) return;
    navLinks.forEach(function (l) { l.classList.toggle('active', l === link); });
    activeLink = link;
    if (move) movePill(link);
  }
  navLinks.forEach(function (link) {
    link.addEventListener('mouseenter', function () { movePill(link); });
    link.addEventListener('focus', function () { movePill(link); });
  });
  if (nav) nav.addEventListener('mouseleave', function () { movePill(activeLink); });
  function refreshPill() {
    if (activeLink) movePill(activeLink);
  }
  window.addEventListener('resize', refreshPill);
  window.addEventListener('load', refreshPill);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(refreshPill);

  /* ---------- Active section ---------- */
  var sections = ['research', 'publications', 'cv', 'media']
    .map(function (id) { return document.getElementById(id); })
    .filter(Boolean);
  var linkFor = {};
  navLinks.forEach(function (l) {
    var href = l.getAttribute('href') || '';
    if (href.charAt(0) === '#') linkFor[href.slice(1)] = l;
  });
  if ('IntersectionObserver' in window && sections.length) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          var link = linkFor[entry.target.id];
          if (link) setActive(link, true);
        }
      });
    }, { rootMargin: '-42% 0px -52% 0px', threshold: 0 });
    sections.forEach(function (s) { spy.observe(s); });
  }
  if (navLinks.length) {
    var initialLink = nav.querySelector('a.active') || (sections.length ? navLinks[0] : null);
    if (initialLink) setActive(initialLink, false);
  }
  requestAnimationFrame(refreshPill);

  /* ---------- Mobile menu ---------- */
  var menuBtn = document.getElementById('menuBtn');
  var menu = document.getElementById('mobileMenu');
  function closeMenu() {
    if (!menu) return;
    menu.classList.remove('open');
    document.body.classList.remove('menu-open');
    if (menuBtn) {
      menuBtn.textContent = 'Menu';
      menuBtn.setAttribute('aria-expanded', 'false');
    }
    menu.querySelectorAll('a').forEach(function (a) { a.style.transitionDelay = '0ms'; });
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      if (open) showHeader();
      document.body.classList.toggle('menu-open', open);
      menuBtn.textContent = open ? 'Close' : 'Menu';
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      menu.querySelectorAll('a').forEach(function (a, i) {
        a.style.transitionDelay = open ? (80 + i * 55) + 'ms' : '0ms';
      });
    });
    menu.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', closeMenu); });
  }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeMenu();
  });

  /* ---------- Reveal ---------- */
  var reveals = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('in'); });
  } else {
    var revealObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          revealObs.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -4% 0px', threshold: 0.02 });
    reveals.forEach(function (el) { revealObs.observe(el); });
  }

  /* ---------- Research rail: keep keyboard-focused cards in view ---------- */
  var researchRail = document.querySelector('#research .threads');
  if (researchRail) {
    researchRail.addEventListener('focusin', function (event) {
      if (!window.matchMedia('(max-width: 640px)').matches) return;
      var card = event.target.closest('.thread');
      if (card) card.scrollIntoView({ block: 'nearest', inline: 'start', behavior: 'auto' });
    });
  }

  /* ---------- Count up ---------- */
  var counters = document.querySelectorAll('[data-count]');
  function countUp(el) {
    var target = parseInt(el.getAttribute('data-count'), 10);
    if (isNaN(target)) return;
    if (reduce) { el.textContent = target; return; }
    var start = null;
    var dur = 1500;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if (counters.length) {
    if (!('IntersectionObserver' in window)) {
      counters.forEach(countUp);
    } else {
      var countObs = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            countUp(entry.target);
            countObs.unobserve(entry.target);
          }
        });
      }, { threshold: 0.6 });
      counters.forEach(function (el) { countObs.observe(el); });
    }
  }

  /* ---------- Cursor glow ---------- */
  var glow = document.getElementById('cursorGlow');
  if (glow && finePointer && !reduce) {
    var gx = window.innerWidth / 2, gy = window.innerHeight / 3;
    var tx = gx, ty = gy;
    document.addEventListener('mousemove', function (e) {
      tx = e.clientX;
      ty = e.clientY;
      glow.style.opacity = '1';
    }, { passive: true });
    document.addEventListener('mouseleave', function () { glow.style.opacity = '0'; });
    (function loop() {
      gx += (tx - gx) * 0.08;
      gy += (ty - gy) * 0.08;
      glow.style.transform = 'translate(' + (gx - 310) + 'px,' + (gy - 310) + 'px)';
      requestAnimationFrame(loop);
    })();
  }

  /* ---------- 3D tilt ---------- */
  if (finePointer && !reduce) {
    document.querySelectorAll('[data-tilt]').forEach(function (el) {
      var raf = null;
      var max = el.classList.contains('portrait-card') ? 7 : 4;
      el.addEventListener('mousemove', function (e) {
        var r = el.getBoundingClientRect();
        var px = (e.clientX - r.left) / r.width - 0.5;
        var py = (e.clientY - r.top) / r.height - 0.5;
        if (raf) cancelAnimationFrame(raf);
        raf = requestAnimationFrame(function () {
          el.style.transform =
            'perspective(900px) rotateX(' + (-py * max) + 'deg) rotateY(' + (px * max) + 'deg) translateY(-3px)';
        });
      });
      el.addEventListener('mouseleave', function () {
        if (raf) cancelAnimationFrame(raf);
        el.style.transform = '';
      });
    });
  }

  /* ---------- Toast ---------- */
  var toast = document.getElementById('toast');
  var toastTimer;
  function showToast(msg) {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 2400);
  }

  /* ---------- BibTeX ---------- */
  var BIB = {
    hong2026uxbench: {
      type: 'inproceedings',
      title: 'UXBench: Benchmarking User Experience in AI Assistants',
      authors: 'Hong, Mengze and Zeng, Xia and Lei, Zeyang and Wang, Sheng and Zhang, Chen Jason and Jiang, Di',
      booktitle: 'Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP)',
      year: '2026',
      url: 'https://aclanthology.org/2026.emnlp-main.1683/'
    },
    hong2026omnilife: {
      type: 'article',
      title: 'Omni-Life: Benchmarking Omnimodal Real-Time AI Assistants in People\'s Daily Lives',
      authors: 'Hong, Mengze and Shang, Z. and Liang, D. and others',
      journal: 'arXiv preprint arXiv:2611.02835',
      year: '2026',
      url: 'https://arxiv.org/abs/2611.02835'
    },
    hong2026orchestration: {
      type: 'inproceedings',
      title: 'Orchestration-Free Customer Service Automation: A Privacy-Preserving and Flowchart-Guided Framework',
      authors: 'Hong, Mengze and Zhang, Chen Jason and Guo, Zichang and Gu, Hanlin and Jiang, Di and Li, Qing',
      booktitle: 'Proceedings of the ACM Web Conference 2026 (WWW), Industry Track',
      year: '2026',
      url: 'https://arxiv.org/abs/2602.15377'
    },
    hong2025dialin: {
      type: 'inproceedings',
      title: 'Dial-In LLM: Human-Aligned LLM-in-the-loop Intent Clustering for Customer Service Dialogues',
      authors: 'Hong, Mengze and Ng, Wailing and Zhang, Chen Jason and Song, Yuanfeng and Jiang, Di',
      booktitle: 'Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP)',
      year: '2025',
      url: 'https://aclanthology.org/2025.emnlp-main.300/'
    },
    hong2026exhibition: {
      type: 'inproceedings',
      title: 'ExhibitionBench: A Multi-Source, Multi-Task Benchmark for Evaluating LLMs as Exhibition Curation Assistants',
      authors: 'Hong, Mengze and Sun, Yanjie and Zhu, Mengyao and Zhang, Chen Jason and Jiang, Di',
      booktitle: 'Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP), Industry Track',
      year: '2026',
      url: 'https://aclanthology.org/2026.emnlp-industry.228/'
    },
    hong2025qualbench: {
      type: 'inproceedings',
      title: 'QualBench: Benchmarking Chinese LLMs with Localized Professional Qualifications for Vertical Domain Evaluation',
      authors: 'Hong, Mengze and Ng, Wailing and Zhang, Chen Jason and Jiang, Di',
      booktitle: 'Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP)',
      year: '2025',
      url: 'https://aclanthology.org/2025.emnlp-main.303/'
    },
    hong2026federated: {
      type: 'inproceedings',
      title: 'Federated Heterogeneous Language Model Optimization for Hybrid Automatic Speech Recognition',
      authors: 'Hong, Mengze and Gu, Yi and Jiang, Di and Gu, Hanlin and Zhang, Chen Jason and Wang, Lu and Su, Zhiyang',
      booktitle: 'Proceedings of the 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)',
      year: '2026',
      url: 'https://ieeexplore.ieee.org/document/11460729'
    }
  };

  function bibtex(key) {
    var b = BIB[key];
    if (!b) return '';
    var fields = [
      ['title', b.title],
      ['author', b.authors]
    ];
    if (b.booktitle) fields.push(['booktitle', b.booktitle]);
    if (b.journal) fields.push(['journal', b.journal]);
    fields.push(['year', b.year]);
    if (b.pages) fields.push(['pages', b.pages]);
    if (b.doi) fields.push(['doi', b.doi]);
    if (b.url) fields.push(['url', b.url]);
    var body = fields.map(function (f) {
      return '  ' + (f[0] + '     ').slice(0, 9) + ' = {' + f[1] + '}';
    }).join(',\n');
    return '@' + b.type + '{' + key + ',\n' + body + '\n}';
  }

  function fallback(text, done) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand('copy');
      done();
    } catch (e) {
      showToast('Copy failed — select manually');
    }
    document.body.removeChild(ta);
  }

  document.querySelectorAll('.cite-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var key = btn.getAttribute('data-bibkey');
      var text = bibtex(key);
      if (!text) return;
      var done = function () {
        showToast('BibTeX copied to clipboard');
        var old = btn.textContent;
        var oldAria = btn.getAttribute('aria-label');
        var compact = !!btn.closest('#publications') &&
          window.matchMedia('(max-width: 640px)').matches;
        btn.textContent = compact ? '✓' : 'Copied ✓';
        if (compact) btn.setAttribute('aria-label', 'BibTeX copied to clipboard');
        setTimeout(function () {
          btn.textContent = old;
          if (compact) {
            if (oldAria === null) btn.removeAttribute('aria-label');
            else btn.setAttribute('aria-label', oldAria);
          }
        }, 1800);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done).catch(function () { fallback(text, done); });
      } else {
        fallback(text, done);
      }
    });
  });

  /* ---------- GitHub stars ---------- */
  var starEls = document.querySelectorAll('[data-repo]');
  if (starEls.length) {
    var cacheKey = 'mh-stars-v1';
    var cache = {};
    try { cache = JSON.parse(sessionStorage.getItem(cacheKey) || '{}'); } catch (e) {}
    starEls.forEach(function (el) {
      var repo = el.getAttribute('data-repo');
      if (typeof cache[repo] === 'number') {
        el.textContent = '★ ' + cache[repo];
        return;
      }
      fetch('https://api.github.com/repos/' + repo, { headers: { Accept: 'application/vnd.github+json' } })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (data) {
          if (!data || typeof data.stargazers_count !== 'number') return;
          el.textContent = '★ ' + data.stargazers_count;
          cache[repo] = data.stargazers_count;
          try { sessionStorage.setItem(cacheKey, JSON.stringify(cache)); } catch (e) {}
        })
        .catch(function () {});
    });
  }

  /* ---------- Smooth anchors with header offset ---------- */
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var id = a.getAttribute('href');
      if (!id || id === '#') return;
      var target = document.querySelector(id);
      if (!target) return;
      e.preventDefault();
      var top = target.getBoundingClientRect().top + window.scrollY - 96;
      window.scrollTo({ top: top, behavior: reduce ? 'auto' : 'smooth' });
      history.replaceState(null, '', id);
    });
  });
})();
