#!/usr/bin/env python3
"""Generate publications/index.html from structured data."""
import os, html, re

from pathlib import Path
OUT = str(Path(__file__).resolve().parents[1] / "publications" / "index.html")

# kind: paper | demo | ea | workshop | preprint
# ccf: A / B / C / None
PAPERS = [
    dict(year=2026, kind="paper", ccf="A", oral=True, first=True,
         title="Orchestration-Free Customer Service Automation: A Privacy-Preserving and Flowchart-Guided Framework",
         authors="**Mengze Hong**, Chen Jason Zhang, Zichang Guo, Hanlin Gu, Di Jiang, Qing Li",
         venue="The Web Conference (WWW) 2026 · Industry Track", note="Oral presentation",
         cites=2, paper="https://arxiv.org/abs/2602.15377",
         code="https://github.com/mengze-hong/Flowchart-Guided-Service-Automation",
         cite="hong2026orchestration"),
    dict(year=2026, kind="paper", ccf="B", first=True,
         title="UXBench: Benchmarking User Experience in AI Assistants",
         authors="**Mengze Hong**, Xia Zeng, Zeyang Lei, Sheng Wang, Chen Jason Zhang, Di Jiang, et al.",
         venue="EMNLP 2026 · Main Conference", note="7,400 instances from 70K real interactions",
         cites=7, paper="https://aclanthology.org/2026.emnlp-main.1683/",
         code="https://github.com/mengze-hong/UXBench",
         hf="https://huggingface.co/datasets/mengze-hong/UXBench", cite="hong2026uxbench"),
    dict(year=2026, kind="paper", ccf="B", first=True,
         title="ExhibitionBench: A Multi-Source, Multi-Task Benchmark for Evaluating LLMs as Exhibition Curation Assistants",
         authors="**Mengze Hong**, Yanjie Sun, Mengyao Zhu, Chen Jason Zhang, Di Jiang, et al.",
         venue="EMNLP 2026 · Industry Track", note="23,658 cultural artifacts, 29 systems",
         cites=0, paper="https://aclanthology.org/2026.emnlp-industry.228/",
         code="https://github.com/mengze-hong/ExhibitionBench", cite="hong2026exhibition"),
    dict(year=2026, kind="paper", ccf="B", first=True,
         title="Federated Heterogeneous Language Model Optimization for Hybrid Automatic Speech Recognition",
         authors="**Mengze Hong**, Yi Gu, Di Jiang, Hanlin Gu, Chen Jason Zhang, Lu Wang, Zhiyang Su",
         venue="ICASSP 2026", note="Federated LM merging for privacy-preserving ASR",
         cites=2, paper="https://ieeexplore.ieee.org/document/11460729",
         arxiv="https://arxiv.org/abs/2603.04945", cite="hong2026federated"),
    dict(year=2026, kind="ea", ccf="A", first=False, role="Co-author",
         title="How Learners Engage with an LLM-Based Pedagogical Conversational Agent During Music Form Analysis",
         authors="Lingxi Jin, et al. · **Mengze Hong**, co-author",
         venue="CHI 2026 · Extended Abstracts", note="Late-breaking work",
         cites=6, paper="https://doi.org/10.1145/3772363.3798900"),
    dict(year=2026, kind="paper", ccf=None, first=True,
         title="Pairwise Judgment Formulation for Semantic Embedding Model in Web Search",
         authors="**Mengze Hong**, et al.",
         venue="IEEE BigComp 2026", note="Web search · semantic embedding",
         cites=2, paper="https://doi.org/10.1109/BigComp68355.2026.00072",
         arxiv="https://arxiv.org/abs/2408.04197"),
    dict(year=2026, kind="demo", ccf="A", first=True,
         title="CiteLLM: An Agentic Platform for Trustworthy Scientific Reference Discovery",
         authors="**Mengze Hong**, et al.",
         venue="The Web Conference (WWW) 2026 · Demo", note="Agentic reference discovery",
         cites=2, paper="https://arxiv.org/abs/2602.23075"),
    dict(year=2026, kind="demo", ccf="A", first=True,
         title="Multimodal Peer Review Simulation with Actionable To-Do Recommendations for Community-Aware Manuscript Revisions",
         authors="**Mengze Hong**, et al.",
         venue="The Web Conference (WWW) 2026 · Demo", note="Peer-review simulation",
         cites=1, paper="https://arxiv.org/abs/2511.10902",
         code="https://github.com/mengze-hong/multimodal-peer-review-simulation"),
    dict(year=2026, kind="preprint", ccf=None, first=True,
         title="Omni-Life: Benchmarking Omnimodal Real-Time AI Assistants in People's Daily Lives",
         authors="**Mengze Hong**, et al.",
         venue="arXiv preprint", note="Omnimodal, real-time evaluation",
         cites=1, paper="https://arxiv.org/abs/2611.02835"),
    dict(year=2026, kind="preprint", ccf=None, first=True,
         title="UXBench Pro: Benchmarking Personalized User Experience in Multi-Turn Dialogue Interactions",
         authors="**Mengze Hong**, et al.",
         venue="arXiv preprint", note="Personalized, multi-turn evaluation",
         cites=0, paper="https://arxiv.org/abs/2610.11638"),
    dict(year=2026, kind="preprint", ccf=None, first=False, role="Co-author",
         title="Can LLM Agents Resolve Service Failures? Simulating Multi-Turn Complaint Handling under Information Asymmetry",
         authors="Wailing Ng, **Mengze Hong**, et al.",
         venue="arXiv preprint", note="Multi-turn complaint handling",
         cites=0, paper="https://arxiv.org/abs/2610.24733"),
    dict(year=2026, kind="preprint", ccf=None, first=True,
         title="RAL2M: Retrieval Augmented Learning-To-Match Against Hallucination in Compliance-Guaranteed Service Systems",
         authors="**Mengze Hong**, et al.",
         venue="arXiv preprint", note="Retrieval · hallucination control",
         cites=2, paper="https://arxiv.org/abs/2601.02917"),
    dict(year=2026, kind="preprint", ccf=None, first=True,
         title="Vulnerabilities of Audio-Based Biometric Authentication Systems Against Deepfake Speech Synthesis",
         authors="**Mengze Hong**, et al.",
         venue="arXiv preprint", note="Audio deepfakes · biometric security",
         cites=6, paper="https://arxiv.org/abs/2601.02914"),
    dict(year=2025, kind="paper", ccf="B", first=True,
         title="Dial-In LLM: Human-Aligned LLM-in-the-loop Intent Clustering for Customer Service Dialogues",
         authors="**Mengze Hong**, Wailing Ng, Chen Jason Zhang, Yuanfeng Song, Di Jiang",
         venue="EMNLP 2025 · Main Conference", note="100K+ real service calls, 1,507 intent clusters",
         cites=31, paper="https://aclanthology.org/2025.emnlp-main.300/",
         code="https://github.com/mengze-hong/Dial-in-LLM",
         arxiv="https://arxiv.org/abs/2412.09049", cite="hong2025dialin"),
    dict(year=2025, kind="paper", ccf="B", first=True,
         title="QualBench: Benchmarking Chinese LLMs with Localized Professional Qualifications for Vertical Domain Evaluation",
         authors="**Mengze Hong**, Wailing Ng, Chen Jason Zhang, Di Jiang",
         venue="EMNLP 2025 · Main Conference", note="17,000+ questions across six vertical domains",
         cites=16, paper="https://aclanthology.org/2025.emnlp-main.303/",
         code="https://github.com/mengze-hong/QualBench",
         arxiv="https://arxiv.org/abs/2505.05225", cite="hong2025qualbench"),
    dict(year=2025, kind="paper", ccf="B", first=True,
         title="Augmenting Compliance-Guaranteed Customer Service Chatbots: Context-Aware Knowledge Expansion with Large Language Models",
         authors="**Mengze Hong**, et al.",
         venue="EMNLP 2025 · Industry Track", note="Context-aware knowledge expansion",
         cites=20, paper="https://aclanthology.org/2025.emnlp-industry.51/",
         arxiv="https://arxiv.org/abs/2410.12444"),
    dict(year=2025, kind="paper", ccf="B", first=True,
         title="Dialogue Language Model with Large-Scale Persona Data Engineering",
         authors="**Mengze Hong**, et al.",
         venue="NAACL 2025 · Industry Track", note="Persona data engineering at scale",
         cites=12, paper="https://aclanthology.org/2025.naacl-industry.71/",
         arxiv="https://arxiv.org/abs/2412.09034"),
    dict(year=2025, kind="paper", ccf=None, first=False, role="Co-author",
         title="Learning by Teaching: Enhancing Music Learning Through LLM-Based Teachable Agents",
         authors="Lingxi Jin, et al. · **Mengze Hong**, co-author",
         venue="AIED 2025", note="LLM teachable agents in music education",
         cites=16, paper="https://link.springer.com/chapter/10.1007/978-3-031-98462-4_19"),
    dict(year=2025, kind="workshop", ccf=None, first=False, role="Co-author",
         title="Exploring the Impact of an LLM-Powered Teachable Agent on Learning Gains and Cognitive Load in Music Education",
         authors="Lingxi Jin, et al. · **Mengze Hong**, co-author",
         venue="CHI 2025 · Workshop on Augmented Educators and AI", note="Workshop paper, not main proceedings",
         cites=25, paper="https://arxiv.org/abs/2504.00636"),
    dict(year=2025, kind="preprint", ccf=None, first=True,
         title="LLM-in-the-Loop: Replicating Human Insight with LLMs for Better Machine Learning Applications",
         authors="**Mengze Hong**, et al.",
         venue="Authorea preprint", note="Human-in-the-loop ML with LLMs",
         cites=14, paper="https://www.techrxiv.org/doi/10.36227/techrxiv.174495034.42657551", code="https://github.com/mengze-hong/LLM-in-the-loop"),
    dict(year=2024, kind="paper", ccf="C", first=True,
         title="InfantCryNet: A Data-driven Framework for Intelligent Analysis of Infant Cries",
         authors="**Mengze Hong**, et al.",
         venue="ACML 2024", note="Proceedings of Machine Learning Research, vol. 260",
         cites=8, paper="https://proceedings.mlr.press/v260/hong25a.html",
         arxiv="https://arxiv.org/abs/2409.19689"),
    dict(year=2024, kind="preprint", ccf=None, first=False, role="Co-author",
         title="Auto-Demo Prompting: Leveraging Generated Outputs as Demonstrations for Enhanced Batch Prompting",
         authors="Longyu Feng, **Mengze Hong**, et al.",
         venue="arXiv preprint", note="Batch prompting · demonstrations",
         cites=12, paper="https://arxiv.org/abs/2410.01724"),
]

BADGE_LABEL = {"A": "CCF-A", "B": "CCF-B", "C": "CCF-C"}


def badges(p):
    out = []
    if p["ccf"]:
        label = BADGE_LABEL[p["ccf"]]
        cls = "ccf-" + p["ccf"].lower()
        if p["kind"] in ("demo", "ea"):
            cls += " soft"
            label += " · " + ("Demo" if p["kind"] == "demo" else "EA")
        out.append('<span class="badge %s">%s</span>' % (cls, label))
    if p["venue"].startswith("EMNLP "):
        out.append('<span class="badge core">CORE A*</span>')
        out.append('<span class="badge thcpl">THCPL A</span>')
    if p.get("oral"):
        out.append('<span class="badge oral">Oral</span>')
    if not p["first"] and p.get("role"):
        out.append('<span class="badge role">%s</span>' % p["role"])
    if p["kind"] == "preprint":
        out.append('<span class="badge preprint">Preprint</span>')
    if p["kind"] == "workshop":
        out.append('<span class="badge workshop">Workshop</span>')
    return "\n              ".join(out)


def links(p):
    out = []
    if p.get("paper"):
        label = "arXiv ↗" if ("arxiv.org" in p["paper"]) else "Paper ↗"
        out.append('<a href="%s">%s</a>' % (p["paper"], label))
    if p.get("arxiv") and p["kind"] != "preprint":
        out.append('<a href="%s">arXiv ↗</a>' % p["arxiv"])
    if p.get("doi"):
        out.append('<a href="%s">DOI ↗</a>' % p["doi"])
    if p.get("hf"):
        out.append('<a href="%s">HF ↗</a>' % p["hf"])
    if p.get("code"):
        out.append('<a href="%s">Code ↗</a>' % p["code"])
    if p.get("cite"):
        out.append('<button type="button" class="cite-btn" data-bibkey="%s">Cite</button>' % p["cite"])
    return "\n                ".join(out)


def tags(p):
    t = []
    if p["ccf"]:
        t.append("ccf-" + p["ccf"].lower())
    if p.get("oral"):
        t.append("oral")
    if p["first"]:
        t.append("first")
    if p["kind"] == "preprint":
        t.append("preprint")
    elif not p["ccf"]:
        t.append("other")
    return " ".join(t)


def venue_line(p):
    line = ("Preprint %d" % p["year"]) if p["kind"] == "preprint" else p["venue"]
    if p.get("note"):
        line += '<span class="sep">/</span>' + p["note"]
    return line


def row(p):
    cite_txt = "New" if p["cites"] == 0 else "%d citation%s" % (p["cites"], "" if p["cites"] == 1 else "s")
    return """          <article class="pub reveal" data-tags="%s">
            <div class="pub-meta">
              <span class="pub-year">%d</span>
              <div class="badges">
              %s
              </div>
            </div>
            <div class="pub-body">
              <h3 class="pub-title"><a href="%s">%s</a></h3>
              <p class="pub-authors">%s</p>
              <p class="pub-venue">%s</p>
            </div>
            <div class="pub-side">
              <span class="pub-cites">%s</span>
              <div class="pub-links">
                %s
              </div>
            </div>
          </article>""" % (
        tags(p),
        p["year"],
        badges(p),
        p.get("paper", "#"),
        html.escape(p["title"], quote=False),
        re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", p["authors"]),
        venue_line(p),
        cite_txt,
        links(p),
    )


def year_group(year, papers):
    rows = "\n".join(row(p) for p in papers)
    return """      <section class="pub-year-group" data-year="%d">
        <div class="wrap">
          <div class="year-head">
            <h2>%d</h2>
            <span>%d paper%s</span>
          </div>
          <div class="pub-panel">
%s
          </div>
        </div>
      </section>""" % (year, year, len(papers), "" if len(papers) == 1 else "s", rows)


years = sorted({p["year"] for p in PAPERS}, reverse=True)
groups = "\n".join(year_group(y, [p for p in PAPERS if p["year"] == y]) for y in years)
counts = {
    "all": len(PAPERS),
    "ccf-a": sum(1 for p in PAPERS if p["ccf"] == "A"),
    "ccf-b": sum(1 for p in PAPERS if p["ccf"] == "B"),
    "ccf-c": sum(1 for p in PAPERS if p["ccf"] == "C"),
    "other": sum(1 for p in PAPERS if not p["ccf"] and p["kind"] != "preprint"),
    "preprint": sum(1 for p in PAPERS if p["kind"] == "preprint"),
}
first_author = sum(1 for p in PAPERS if p["first"])
total_cites = 169  # Scholar profile total; paper-level sums exclude unlisted work
print(counts, "first", first_author, "profile cites", total_cites, "listed sum", sum(p["cites"] for p in PAPERS))

HTML = """<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Publications — Mengze's Page</title>
  <meta name="description" content="The complete publication record of Mengze Hong: 22 papers on human-centered AI evaluation, dialogue systems, and deployable agents, with CCF ranks, oral labels, and links to papers and code.">
  <meta name="author" content="Mengze Hong">
  <link rel="canonical" href="https://mengzehong.com/publications/">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Publications — Mengze's Page">
  <meta property="og:description" content="Papers on human-centered AI evaluation, dialogue systems, and deployable agents.">
  <meta property="og:url" content="https://mengzehong.com/publications/">
  <meta property="og:image" content="https://mengzehong.com/assets/img/og.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#f6f8fb">
  <link rel="icon" href="../assets/img/favicon.png?v=20261203-favicon-larger" type="image/png">
  <link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png">
  <link rel="preload" href="../assets/fonts/Rubik.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="../assets/fonts/IBMPlexMono-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="../assets/css/main.css?v=20261203-hover-clean">
  <script>
    (function () {
      try {
        var t = localStorage.getItem('mh-theme');
        if (t) document.documentElement.setAttribute('data-theme', t);
      } catch (e) {}
    })();
  </script>
</head>
<body>
  <div class="bg-grid" aria-hidden="true"></div>
  <a class="skip" href="#main">Skip to content</a>
  <div class="scroll-progress" id="scrollProgress" aria-hidden="true"></div>

  <header class="site-header" id="header">
    <a class="brand" href="../" aria-label="Mengze's Page, home">
      <span class="brand-mark" aria-hidden="true"><img src="../assets/img/pixel-coconut-logo.png" alt="" width="48" height="48" decoding="async"></span>
      <span class="brand-name">Mengze's Page</span>
    </a>
    <nav class="nav" id="nav" aria-label="Primary">
      <span class="nav-pill" id="navPill" aria-hidden="true"></span>
      <a href="../#research"><span>01</span>Research</a>
      <a href="../#publications" class="active"><span>02</span>Publications</a>
      <a href="../#cv"><span>03</span>Experience</a>
      <a href="../#media"><span>04</span>Media</a>
    </nav>
    <div class="header-tools">
      <button class="theme-toggle" id="themeToggle" type="button" aria-label="Toggle color theme">
        <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2v2.4M12 19.6V22M2 12h2.4M19.6 12H22M4.9 4.9l1.7 1.7M17.4 17.4l1.7 1.7M19.1 4.9l-1.7 1.7M6.6 17.4l-1.7 1.7"/></svg>
        <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a7 7 0 0 0 10.5 10.5Z"/></svg>
      </button>
      <a class="btn btn-ghost" href="mailto:mengze.hong@connect.polyu.hk">Contact</a>
      <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="mobileMenu">Menu</button>
    </div>
  </header>

  <div class="mobile-menu" id="mobileMenu">
    <a href="../#research">Research <span>01</span></a>
    <a href="../#publications">Publications <span>02</span></a>
    <a href="../#cv">Experience <span>03</span></a>
    <a href="../#media">Media <span>04</span></a>
    <div class="mm-foot">
      <a href="mailto:mengze.hong@connect.polyu.hk">Email</a>
      <a href="https://scholar.google.com/citations?user=2_sHYb0AAAAJ&amp;hl=en">Scholar</a>
      <a href="https://github.com/mengze-hong">GitHub</a>
    </div>
  </div>

  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <div>
          <span class="page-eyebrow"><i></i>Publication record · 2024 — 2026</span>
          <h1 class="page-title">The full <em>record.</em></h1>
          <p class="page-intro">Papers on human-centered AI evaluation, dialogue systems, and deployable agents. Ranks follow the 2026 CCF catalogue; workshop, demo, and extended-abstract tracks are labelled separately.</p>
        </div>
        <p class="page-intro">Click any title to read the paper. Where code exists, it is linked next to the paper — because a benchmark is only useful when other people can run it.</p>
      </div>
      <div class="wrap">
        <div class="stats">
          <div class="stat"><b>%d</b><span>Papers</span></div>
          <div class="stat"><b>%d</b><span>First-author</span></div>
          <div class="stat"><b>%d</b><span>Citations</span></div>
          <div class="stat"><b>8</b><span>h-index</span></div>
        </div>
      </div>
    </section>

    <div class="filter-bar" role="group" aria-label="Filter publications">
      <div class="filters">
        <button class="filter active" type="button" data-filter="all">All <span class="filter-count">%d</span></button>
        <button class="filter" type="button" data-filter="ccf-a">CCF-A <span class="filter-count">%d</span></button>
        <button class="filter" type="button" data-filter="ccf-b">CCF-B <span class="filter-count">%d</span></button>
        <button class="filter" type="button" data-filter="ccf-c">CCF-C <span class="filter-count">%d</span></button>
        <button class="filter" type="button" data-filter="other">Other <span class="filter-count">%d</span></button>
        <button class="filter" type="button" data-filter="preprint">Preprints <span class="filter-count">%d</span></button>
      </div>
      <span class="filter-count" id="shownCount">Showing %d of %d</span>
    </div>

    <div id="pubList">
%s
    </div>

    <div class="empty-state" id="emptyState">No papers in this category — yet.</div>

    <div class="page-note">
      <div class="wrap">
        <span>Citation counts from Google Scholar, December 2026. CCF ranks per the 2026 catalogue.</span>
        <span>Last updated 2 December 2026</span>
      </div>
    </div>
  </main>

  <footer class="footer">
    <div class="footer-card footer-card-sm">
      <div>
        <span class="footer-eyebrow">Back to</span>
        <h2 class="footer-title-sm">The <em>front page.</em></h2>
      </div>
      <div class="footer-quick-links">
        <a class="footer-mail" href="../">mengzehong.com <span>↗</span></a>
        <button class="back-to-top" type="button" aria-label="Back to top"><span>Back to top</span><span class="top-arrow" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5m-6 6 6-6 6 6"/></svg></span></button>
      </div>
    </div>
  </footer>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <script src="../assets/js/main.js?v=20261203-hover-clean"></script>
  <script>
    (function () {
      var buttons = Array.prototype.slice.call(document.querySelectorAll('.filter'));
      var rows = Array.prototype.slice.call(document.querySelectorAll('.pub'));
      var groups = Array.prototype.slice.call(document.querySelectorAll('.pub-year-group'));
      var shown = document.getElementById('shownCount');
      var empty = document.getElementById('emptyState');
      function apply(filter) {
        var visible = 0;
        rows.forEach(function (row) {
          var match = filter === 'all' || (' ' + row.getAttribute('data-tags') + ' ').indexOf(' ' + filter + ' ') !== -1;
          row.classList.toggle('hidden', !match);
          if (match) visible++;
        });
        groups.forEach(function (g) {
          var n = g.querySelectorAll('.pub:not(.hidden)').length;
          g.classList.toggle('hidden', n === 0);
          var countEl = g.querySelector('.year-head span');
          if (countEl) countEl.textContent = n + (n === 1 ? ' paper' : ' papers');
        });
        if (shown) shown.textContent = 'Showing ' + visible + ' of ' + rows.length;
        if (empty) empty.classList.toggle('show', visible === 0);
      }
      buttons.forEach(function (btn) {
        btn.addEventListener('click', function () {
          buttons.forEach(function (b) { b.classList.remove('active'); });
          btn.classList.add('active');
          apply(btn.getAttribute('data-filter'));
          var listTop = document.getElementById('pubList').offsetTop - 130;
          if (window.scrollY > listTop) {
            window.scrollTo({ top: listTop, behavior: 'smooth' });
          }
        });
      });
    })();
  </script>
</body>
</html>
""" % (
    len(PAPERS), first_author, total_cites,
    counts["all"], counts["ccf-a"], counts["ccf-b"], counts["ccf-c"], counts["other"], counts["preprint"],
    len(PAPERS), len(PAPERS), groups,
)

HTML = "\n".join(line.rstrip() for line in HTML.splitlines()) + "\n"
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(HTML)
print("wrote", OUT, len(HTML), "bytes")
