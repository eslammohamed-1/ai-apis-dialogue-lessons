---
name: beginner-dialogue-lesson
description: "Create or rewrite programming and AI lessons as detailed, human mentor-junior dialogues in Egyptian Arabic between Alaa (experienced senior) and Islam (true beginner learner). Use when the learner is still learning Python or another programming language while also learning the lesson's technical topic, including multi-lesson course series that must remember what was already taught. Covers syntax, execution flow, data types, errors, libraries, API concepts, engineering decisions, testing, and production concerns step by step without mechanical repetition. Triggers: درس حواري، حوار علاء وإسلام، اشرح الدرس كحوار، حوّل الدرس لحوار، درس برمجة للمبتدئين، dialogue lesson, mentor dialogue."
---

# Beginner Dialogue Lesson

Create a complete lesson as a realistic teaching session between:

- **إسلام**: a genuine beginner. His starting knowledge is defined by the learner state (see Course memory). Without a learner state, he does not understand Python syntax, data types, functions, classes, objects, imports, errors, SDK responses, or the lesson's advanced topic.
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
     1. *Problem & intuition hook* (zero code, no CLI/KPI dump; surface Islam's smart intuitive misconception).
     2. *Visual mental model* (analogy + flow/timeline + only the 2–3 core constraints).
     3. *Incremental core code* (just-in-time Python, one novelty per scene, runtime trace + silent/crash bug contrast).
     4. *Production function & reverse code review* (Islam explains the code to Alaa and spots edge cases).
     5. *Hands-on lab, CLI execution & practice* (terminal commands, offline boundary/math verification, broken-code exercise, transfer challenge).
     6. *Engineering reference & ecosystem* (decision tree, cross-provider comparison, full pricing/traps/troubleshooting tables).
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
   - When a shell/code-execution tool is available, extract every code block marked runnable and actually run it (use a scratch folder; never real secrets). Confirm that printed outputs, types, and error messages shown in the lesson match the real run; fix the lesson when they differ.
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

- Teach the programming language and the advanced topic simultaneously.
- **Never leave a code or CLI block "silent":** every Python snippet, terminal command block, cross-provider example, and CLI router must have human dialogue between علاء and إسلام walking through any new construct, execution order, types, and edge cases — never dump a code block with only a one-line footnote.
- **Never skim Python fundamentals:** on first appearance (per learner state), teach `import` vs `from ... import`, Class (`Client`) vs Object (`Client()`), dunder variables (`__file__`, `__name__`), file handle `f` vs `f.read()`, `\n` & string rules, indentation scope, `def` parameters vs arguments, `return` vs `print`, dot vs `[]` access, CLI env vars, and `argparse` in real dialogue — never brush past them as assumed.
- **Teach real traceback reading:** include a dedicated failure/debugging walkthrough reading multi-line Python tracebacks bottom-up and separating local/config errors from retryable vs non-retryable API failures.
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
