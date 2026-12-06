# Lesson Output Template (6-Stage Cognitive Arc)

Structure every lesson along this 6-stage cognitive arc. Adapt section names and comparisons to the topic, but **never dump environment/CLI setup, abstract math, or broad comparison tables before the learner understands the core problem, mental model, and primary code**.

If the lesson is split into parts (see "Budget the length" in `SKILL.md`), each part covers Stages 1–4 for its slice plus a focused lab/checkpoint from Stage 5; full comparisons and reference tables go in the final part.

**Checkpoint rule:** place 3–4 short `Checkpoint` boxes at natural transitions (after the mental model, after core code, and after production/comparison nuances). Each checkpoint poses one realistic prediction, spot-the-bug, or engineering trade-off question; Islam answers first (sometimes imperfectly), and the verification sits inside `<details class="disclosure">` in HTML.

---

## Stage 1 · الصدمة والمشكلة (Problem & Intuition Hook — Zero Code)

- Open with a concrete real-world scenario (cost leak, failure, latency, or broken workflow) — no CLI commands or parameter walls yet.
- State briefly where Islam starts (from `learner-state.md`) and what new language + domain tools he will gain.
- Let Islam propose the **smart, intuitive beginner solution** that happens to fail in reality (e.g. "send it once in the morning so the server remembers it").
- Alaa diagnoses why that intuition clashes with how the system actually works, setting up the mental model.

## Stage 2 · النموذج الذهني البصري (Visual Mental Model — Before Language Syntax)

- Explain how the system/runtime works under the hood using a concrete everyday analogy + visual flow/comparison/timeline diagrams + 3 data/state snapshot frames (`.frames-wrap`).
- Let Islam deduce the golden rule himself from the visual trace.
- Introduce **only the 2–3 core rules/constraints** needed to reason about the topic (save broad reference matrices for Stage 6).
- End with a short **Checkpoint** testing the mental model.

## Stage 3 · البناء التدريجي للكود الأساسي (Incremental Core Code — Just-in-Time Language Teaching)

Build the main working solution in 2–4 small scenes in the target language (Python, JavaScript, etc.). Introduce each syntax construct **at the exact moment a real problem in the code requires it**:

### Scene pattern

1. **Goal / naive attempt:** Islam suggests or writes the obvious beginner version.
2. **Diagnostic question:** Alaa asks what happens at runtime, across environments (e.g. Windows/Browser/production), on nullish/missing values (`None`, `undefined`, `NaN`), or at scale.
3. **Clean code block:** focused snippet (runnable locally or clearly marked `illustrative`).
4. **Dialogue + execution trace:** explain new syntax on first appearance, trace values and runtime types left-to-right (`type()` in Python, `typeof` in JS), and test predictions.
5. **Contrast with the silent/runtime failure:** show the broken version (either a real runtime error read carefully, or a silent logic/coercion/cost bug that raises no exception) so Islam learns *how to diagnose*, not just copy.
6. **One reusable rule** + a **Checkpoint** at the end of the stage.

## Stage 4 · النقل لمشروع إنتاجي والمراجعة العكسية (Realistic Feature & Reverse Code Review)

- Assemble the concept into a realistic function/module (e.g. Python `def ...(...) -> dict:` or JavaScript `function ...(...)`) with clean inputs, safe defaults/validation, and structured return values instead of bare `print()`/`console.log()`.
- **Reverse Code Review:** Alaa hands the mic to Islam — Islam traces the full function from input to `return`, states runtime types, and spots subtle production edge cases (e.g. `NaN`, empty string, `None`/`undefined`, coerced values, fallback masking). Alaa refines only what remains.

## Stage 5 · المختبر العملي والتشغيل والتمرين (Hands-On Lab, Runtime & Practice)

Now that every concept has meaning in Islam's head, move to hands-on execution and testing:

1. **Environment & execution setup:** running locally with `python3` / `node` / Browser DevTools console (plus env vars/packages only when needed by the lesson).
2. **Offline lab & edge-case verification:** small 100% runnable local experiments verifying happy and boundary cases (e.g. `ZeroDivisionError`, `None`, `NaN`, `'1991' + 18`, implicit coercion vs explicit conversion, empty input). Walk through every lab snippet line-by-line in human dialogue — never leave lab or terminal blocks undiscussed.
3. **Failure & Error Reading Scene:** show real runtime errors (`TypeError`, `ReferenceError`, `FileNotFoundError`, `ValidationError`, `ValueError`, etc.) and teach Islam how to diagnose a traceback/stack trace (last line error type + message → originating expression/line) AND distinguish silent bugs (wrong output without a crash); cover retryable (`429`/`503`) vs non-retryable (`400`/`401`) errors when external APIs apply.
4. **Practice & transfer:**
   - Broken real-world code from a teammate to diagnose and fix (progressive hints + diff solution hidden in `<details>`).
   - Quick self-check questions (answers hidden in `<details>`).
   - Blank-page transfer challenge in a slightly different scenario.

## Stage 6 · التوسّع والمرجع الهندسي (Engineering Reference & Ecosystem)

Place broad comparisons and lookup tables at the end so they enrich the learner without interrupting initial comprehension:

- Engineering decision tree + myths vs reality + connection map to other lessons in the series.
- Relevant ecosystem comparisons ("same goal, different tools/behavior"):
  - For **AI APIs**: cross-provider comparison (Gemini vs OpenAI vs OpenRouter) with code & trade-offs.
  - For **Programming Languages / JS**: comparing language mechanisms or environments (e.g. `Number()` vs `+` coercion, `===` vs `==`, `let`/`const` vs `var`, Browser vs Node, `if/else` vs `switch`).
- Verified rules/limits table (include API pricing/limits tables when the topic involves paid APIs), real-world traps & war stories, quick troubleshooting table, glossary of terms actually used, and the complete reference code/script with full entry-point dialogue (`argparse`/`__main__` for Python CLI scripts, or full standalone JS example/module where applicable).

## After the lesson body · Review Report & Learner State

In HTML, place inside `<footer class="lesson-footer"><details class="disclosure">...</details></footer>` (or compact review bullets + at the end of Markdown):

- Code verification status: what actually ran (with Python/Node/SDK versions) vs what is `illustrative`.
- Official documentation verification summary (when applicable).
- Checklist items consciously skipped, with reasons.
- Link/summary of the updated `learner-state.md`.

## Formatting defaults

- Show code before dissecting its exact runtime behavior, or let Islam propose a short attempt first.
- Distinguish Terminal/Console, Source Code (Python/JS), Output, and Error blocks visually.
- Use diffs instead of repeating long files for two-line fixes.
- Hide hints, exercise solutions, checkpoint verifications, and full reference scripts behind `<details class="disclosure">` in HTML (see `references/html-design-system.md`).
- Never emit mechanical line-by-line AST blocks (`.dxchapter` / `.dxline` / `.pairs`).
