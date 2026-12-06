# HTML Design System

Use this design system whenever producing a standalone `.html` lesson. It produces an interactive, offline-ready, print-friendly Arabic RTL document with `#176460` teal branding, embedded `Plex` / `Cairo` / `JBM` fonts, live search, light/dark scheme toggle, and native collapsible solutions.

## How to build HTML without hitting token limits

Never write the 2 MB base64 font payload manually. Instead:

1. Write only the `<main>` inner HTML to a temporary body fragment file (e.g. `scratch/lesson_body.html`).
2. Wrap it into the final self-contained HTML using `assets/wrap_html.py`:

```sh
python3 <skill_dir>/assets/wrap_html.py scratch/lesson_body.html \
  -o lesson/04-prompt-caching.html \
  --title "درس 04 · Prompt Caching" \
  --page-left "درس 04 · Prompt Caching (علاء وإسلام)" \
  --page-right "سلسلة AI APIs · Gemini أولاً" \
  --placeholder "🔎 ابحث في الدرس..."
```

Pass `--no-fonts` only if an ultra-lightweight file is explicitly requested and internet/system fonts are acceptable.

## Structural and accessibility rules

- **Do NOT generate mechanical `.dxchapter` / `.dxline` / `.pairs` line-by-line AST blocks.** All dialogue belongs inside `.dialogue-wrap` as human turns between إسلام and علاء.
- Use one `<h1>` per page (inside `.hero`), then `<h2>` inside `.sec-h`, `<h3>` for scenes, and `<h4>` for checkpoints/sub-blocks. Do not skip heading levels, and never place headings inside `<summary>`.
- Wrap mixed-direction inline tokens (paths, CLI flags) in `<code>` (automatically `dir="ltr"`, `unicode-bidi: isolate`) or `<bdi dir="ltr">`.
- Put `tabindex="0" role="region" aria-label="..."` on `.table-scroll` wrappers so keyboard users can scroll wide tables.
- Hide exercise hints, full solutions, and checkpoint answers inside `<details class="disclosure"><summary>...</summary><div class="disc-body">...</div></details>`.

## Component catalog

### Hero and quick navigation

```html
<header class="hero">
  <div class="hero-kick">★ اسم السلسلة — النسخة المنقّحة (علاء وإسلام)</div>
  <h1>عنوان الدرس</h1>
  <p class="sub">ملخص واضح للمشكلة والنتيجة العملية.</p>
  <div class="hero-meta">
    <span class="hchip gold">⏱ المدة</span>
    <span class="hchip">✅ تاريخ المراجعة على الدوكس</span>
    <span class="hchip">🧩 مبني على: ...</span>
  </div>
  <div class="hero-goals">
    <div>✓ هدف تعليمي 1</div>
    <div>✓ هدف تعليمي 2</div>
  </div>
</header>

<nav aria-label="تنقل سريع" class="qnav">
  <a href="#sec-story">🧠 عايز أفهم الفكرة<span>الحكاية + المشكلة</span></a>
  <a href="#sec-code">💻 التطبيق خطوة بخطوة<span>حوار علاء وإسلام</span></a>
  <a href="#sec-troubleshoot">🛠️ الحلول والتشخيص<span>مرجع الطوارئ</span></a>
</nav>
```

### Section heading, KPI strip, and scene heading

```html
<div class="sec-h" id="sec-story">
  <span class="sec-num">1</span>
  <h2>عنوان القسم</h2>
  <span class="sec-tag">وصف مختصر</span>
</div>

<div class="kpi-grid">
  <div class="kpi"><div class="val">10%</div><div class="lbl">الشرح</div></div>
  <div class="kpi g"><div class="val">4,096</div><div class="lbl">الشرح</div></div>
  <div class="kpi o"><div class="val">تلقائي</div><div class="lbl">الشرح</div></div>
  <div class="kpi p"><div class="val">0 حرف</div><div class="lbl">الشرح</div></div>
</div>

<h3 class="scene-h">مشهد: عنوان الموقف</h3>
```

### Human dialogue (`dialogue-wrap`)

```html
<div class="dialogue-wrap">
  <div class="dlg junior">
    <div class="who">إسلام · متعلم</div>
    <div class="msg">توقع أو محاولة أو سؤال حقيقي...</div>
  </div>
  <div class="dlg senior">
    <div class="who">علاء · سينيور</div>
    <div class="msg">سؤال تشخيصي أو شرح بشري واضح...</div>
  </div>
</div>
```

### Code boxes (`before`, `after`, `error`, `term`, `openai`, `openrouter`)

```html
<div class="code-box after">
  <div class="code-bar">
    <span class="badge-pill good">يعمل</span>
    <span class="clbl">عنوان المقطع</span>
  </div>
  <pre><code>print("example")</code></pre>
  <div class="code-note"><b>ملاحظة:</b> خلاصة هندسية مركّزة.</div>
</div>
```

For diffs inside `<pre><code>`, wrap deleted/added lines with `<span class="diff-del">- ...</span>` and `<span class="diff-add">+ ...</span>`. For terminal outputs or tracebacks, use `.code-box.term` or `.code-box.error`.

### Visual blocks, tables, rules, checkpoints, and disclosures

- **Comparison:** `.vs-grid` containing `.vs-card.bad` and `.vs-card.good` (with `.flow-row` -> `.fnode` + `.farr`, and `.vs-bullets`).
- **Sequence diagram:** `.seq-box` -> `.seq-lanes` (`.lane-h`, `.lane-h.mid`, `.lane-h.end`) + `.seq-step` (`.snum`).
- **Timeline:** `.tl-box` -> `.tl-title` + `.tl-track` (`.tl-seg.c1`..`c4`) + `.tl-compare` (`.tl-bad`, `.tl-good`).
- **Decision tree:** `.dtree` -> `.dt-row` (`.dt-q` + `.dt-yes`).
- **Myths:** `.myths-grid` -> `.myth`.
- **Tables:** `<div class="table-scroll" tabindex="0" role="region" aria-label="..."><table class="tbl">...</table></div>`.
- **Traps & stories:** `.traps-grid` -> `.trap-card` or `.story-card`.
- **Lesson hub & glossary:** `.hub-wrap` (`.hub-center` + `.hub-grid` -> `.hub-node`), `.gloss-grid` -> `.g-item`, `.quiz-grid` -> `.q-card`.
- **Senior note:** `.dx-sr` -> `.dx-sr-h` + `.dx-sr-row` (`.dx-sr-tag`).
- **Reusable rule:** `<div class="rule-pill"><b>القاعدة:</b> ...</div>`.
- **Chapter checkpoint:**

```html
<div class="checkpoint-box">
  <div class="checkpoint-head">Checkpoint · اختبر فهمك قبل ما نكمل</div>
  <div class="dialogue-wrap">
    <div class="dlg senior"><div class="who">علاء</div><div class="msg">السؤال...</div></div>
    <div class="dlg junior"><div class="who">إسلام</div><div class="msg">محاولة وتوقع إسلام...</div></div>
  </div>
  <details class="disclosure">
    <summary>اضغط لكشف التحقق وتعليق علاء</summary>
    <div class="disc-body">...</div>
  </details>
</div>
```

- **Review report & learner state footer:** place Section 11 inside a collapsible `<details class="disclosure">` inside `<footer class="lesson-footer">` so the learner enjoys a clean lesson while the teacher/author can inspect verification and course-memory updates anytime.
