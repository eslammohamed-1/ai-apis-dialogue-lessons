---
name: beginner-dialogue-lesson
description: "Create or rewrite programming, CS, and AI lessons as detailed, human mentor-junior dialogues in Professional Egyptian Arabic between Alaa (experienced senior) and Islam (curious beginner learner). Works for Python, JavaScript/TypeScript, Web, Databases, AI APIs, or any multi-lesson course series that remembers prior lessons via learner-state.md. Covers syntax, execution flow, runtime types, errors, engineering decisions, testing, and production trade-offs step by step without mechanical repetition. Triggers: درس حواري، حوار علاء وإسلام، اشرح الدرس كحوار، حوّل الدرس لحوار، حوّل المحاضرة لحوار، شرح محاضرة، درس برمجة للمبتدئين، dialogue lesson, mentor dialogue."
---

# Beginner Dialogue Lesson

Create a complete lesson as a realistic teaching session between:

- **إسلام**: a genuine beginner in the target course's scope. His starting knowledge is defined by the course's `learner-state.md` (see Course memory). Without a learner state, assume zero knowledge of the target language's syntax (Python, JavaScript, etc.), data types, functions, objects, errors, or the lesson's domain topic. Never cross-contaminate `learner-state.md` across separate courses (keep one per course folder).
- **علاء**: an experienced senior software/AI engineer and patient teacher. He is an expert relative to Islam at every level used in the lesson: language basics, debugging, libraries, system design, testing, security, and production practice.

## Reference files

| File | When to read |
|---|---|
| `references/dialogue-standard.md` | Before drafting any lesson. |
| `references/example-scene.md` | Before drafting. It is the **gold standard** for tone, rhythm, and depth. Match its quality; do not copy its topic. |
| `references/lesson-template.md` | When planning the structure. |
| `references/html-design-system.md` | When the deliverable is HTML (read before writing HTML markup; use `assets/wrap_html.py` to build the file). |
| `references/learner-state.md` | At the start of every lesson in a series, and again at the end to update it. |
| `references/quality-checklist.md` | During the review pass before delivery. |

## Required inputs

Accept any combination of:

- lesson topic or learning objective;
- source lesson, code, document, transcript, or outline;
- target programming language and libraries;
- desired deliverable such as Markdown, HTML, DOCX, PDF, or slides;
- constraints such as length, environment, provider, or project context;
- **learner state**: an existing `learner-state.md` for the course, or a list of previous lessons.

If source material is supplied, preserve its factual scope, code behavior, choices, and intended outcomes. Do not silently remove a concept. Detect contradictions or outdated API details and label them rather than inventing replacements.

If only a topic is supplied, choose a small realistic project that naturally demonstrates the topic. State material assumptions briefly.

## Course memory

Lessons are often part of a series. Avoid re-teaching mastered basics in every lesson, and avoid assuming knowledge that was never taught.

1. Look for a learner state file: first one the user provides, then `learner-state.md` in the course/output folder. If none exists and the lesson is part of a series, ask once or create one from `references/learner-state.md`.
2. Treat each concept according to its recorded level:
   - **mastered** → use freely; at most a one-line reminder if the context changes its meaning.
   - **introduced** → do not re-explain fully; ask Islam to recall or apply it (second-occurrence rule).
   - **absent / unknown** → teach fully at first appearance.
3. Never upgrade a concept to *mastered* only because it appeared once. It must have been explained, practiced, and applied by Islam independently.
4. After the lesson, produce the updated learner state (new concepts, upgraded levels, recurring misconceptions, open gaps). Save it next to the lesson when files are being written.

## Workflow

1. **Inventory the lesson**
   - List every concept, syntax feature, code block, execution stage, error case, and engineering decision that must be taught.
   - Separate language fundamentals from domain concepts, even though both will be taught together.
   - Mark each item against the learner state: new, recall, or mastered.

2. **Budget the length**
   - Count the *new* concepts in the inventory.
   - Up to ~12 new concepts: one lesson.
   - More than that: split into parts (e.g. الجزء 1، الجزء 2). Each part has its own opening problem, checkpoint, and mini-practice, and ends at a natural stopping point. Tell the user the split plan before writing.
   - When writing files, write and review one part at a time instead of producing a single huge response that may be truncated or lose quality near the end.

3. **Design the 6-stage learning journey**
   - Follow the 6-stage arc in `references/lesson-template.md`:
     1. *Problem & intuition hook* (zero code, no CLI/config dump; surface Islam's smart intuitive misconception).
     2. *Visual mental model* (analogy + flow/timeline/snapshot cards + only the 2–3 core rules/constraints).
     3. *Incremental core code* (just-in-time target language — Python, JavaScript, etc. — one novelty per scene, runtime trace + silent/crash bug contrast).
     4. *Production function / realistic mini-feature & reverse code review* (Islam explains the code to Alaa and spots edge cases).
     5. *Hands-on lab, runtime execution & practice* (terminal / Node / browser console commands, offline/local edge-case verification, real error reading, broken-code exercise, blank-page transfer challenge).
     6. *Engineering reference & comparisons* (decision tree, myths, cross-lesson map, comparison against relevant alternatives — e.g. Gemini vs OpenAI/OpenRouter for AI APIs, or `===` vs `==` / Browser vs Node / `switch` vs `if-else` for JavaScript — plus limits/pricing tables when APIs apply, traps, troubleshooting, glossary, and full reference script).
   - Plan 3–4 **checkpoints** at stage transitions where Islam reasons first before revealing verification.

4. **Draft the dialogue**
   - Match the rhythm and depth of `references/example-scene.md`: Alaa speaks as a natural senior pairing with a teammate, and Islam asks smart, logical beginner questions rooted in genuine curiosity.
   - Make Islam ask realistic beginner questions and make realistic mistakes.
   - Make Alaa ask diagnostic questions before explaining when that helps discovery.
   - Explain each new construct the first time it appears.
   - For important code, explain syntax, runtime sequence, current value and type, purpose, failure mode, and engineering reason.
   - Use prediction before execution and inspect actual types or outputs afterward.

5. **Control repetition**
   - Explain a symbol or idea fully on first appearance (within this lesson *or* the course, per learner state).
   - On the second appearance, ask Islam to recall or apply it.
   - Later, repeat only if the context changes its meaning or Islam makes a plausible related mistake.
   - Merge or remove sections that restate the same concept without adding a new layer.

6. **Add professional depth**
   - Include validation, error handling, security, testing, observability, cost, compatibility, and production trade-offs when relevant.
   - Keep beginner explanations before advanced implications.
   - Distinguish confirmed behavior from version-dependent SDK or provider behavior.

7. **Verify the code for real**
   - When a shell/code-execution tool is available, extract every code block marked runnable and actually run it using the target runtime (e.g., `python3` for Python, `node` for JavaScript — use a scratch folder; never real secrets). Confirm that printed outputs, types, and error messages shown in the lesson match the real run; fix the lesson when they differ.
   - Code needing paid APIs, network, or credentials: run what can run offline (parsing, validation, local logic), and label the rest as `illustrative — not executed`.
   - If no execution tool is available, label all code as not executed. Never write "tested" or "verified" otherwise.

8. **Review pass, then deliver**
   - Go through `references/quality-checklist.md` explicitly, chapter by chapter, and fix failures before delivery. Do not just skim it mentally.
   - Ensure every inventory item is taught once at full depth and reinforced only when useful.
   - Append a short **review report** after the lesson (or in the reply when writing files):
     - code verification result (executed / partially / illustrative);
     - checklist items that were consciously skipped and why;
     - known gaps or assumptions;
     - the updated learner state (or a link to the file).

## Non-negotiable teaching rules

- Teach the target programming language and the lesson's technical topic simultaneously.
- **Never leave a code or CLI block "silent":** every code snippet (Python, JS, SQL, etc.), terminal/console command block, comparison example, and CLI/entry script must have human dialogue between علاء and إسلام walking through any new construct, execution order, types, and edge cases — never dump a code block with only a one-line footnote.
- **Never skim language fundamentals:** on first appearance (per the course's `learner-state.md`), teach core mechanics in real dialogue — in Python: `import`, `Class` vs `Object ()`, `__file__`/`__name__`, `with open`, `def`/`return` vs `print`, dot vs `[]`, `argparse`; in JavaScript/Web: `let`/`const`/`var`, primitive types vs objects, `console.log()`/`typeof`, conversion vs coercion (`Number()`, `NaN`), truthy/falsy, `===` vs `==`, functions/`return`, scope/hoisting, DOM/Browser vs Node runtime — never brush past what the current code uses as "obvious".
- **Teach real error & stack-trace reading:** include a dedicated failure/debugging walkthrough reading real multi-line runtime errors (Python tracebacks bottom-up, or JS `TypeError`/`ReferenceError`/stack traces & silent bugs like `NaN` or `'1991' + 18`), plus retryable vs non-retryable service errors whenever external APIs are involved.
- Do not turn Alaa into a lecturer who delivers long uninterrupted essays.
- Do not make Islam ask perfect questions only to introduce headings.
- Do not explain every closing bracket repeatedly.
- Do not use jargon before giving a plain mental model and concrete example.
- Do not claim code is verified unless it was actually executed.
- Keep code, CLI commands, API identifiers, exception names, and standard English technical terms in English; write **all prose, headings, UI labels, notes, exercises, and review reports in Professional Egyptian Arabic (عامية مصرية احترافية)** — natural senior-engineer Egyptian without street slang and without stiff textbook فصحى.
- Preserve technical precision. A simplified explanation must not become false.

## Default output

Produce one coherent long-form lesson (or a planned set of parts) using the structure in `references/lesson-template.md`, followed by the review report.

- No file type specified → Markdown.
- **HTML requested** (or rewriting an existing `.html` lesson) → read `references/html-design-system.md`, write the clean `<main>` body HTML fragment to a scratch file, and assemble the standalone offline HTML with `assets/wrap_html.py` (uses RTL for Arabic prose, LTR for code, embedded fonts, dark mode, search, and collapsible `<details>` solutions). Never emit mechanical `.dxchapter` / `.dxline` / `.pairs` blocks.
- Other file formats (DOCX, PDF, slides) → create with an available document skill or tool. If no tool exists for that format, write HTML (printable to PDF via browser Print) or Markdown and tell the user how to convert it rather than pretending the file was produced.
