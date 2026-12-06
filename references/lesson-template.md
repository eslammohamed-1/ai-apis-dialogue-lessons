# Lesson Output Template (6-Stage Cognitive Arc)

Structure every lesson along this 6-stage cognitive arc. Adapt section count to the topic, but **never dump CLI setup, abstract metric math, or multi-provider tables before the learner understands the core problem, mental model, and primary code**.

If the lesson is split into parts (see "Budget the length" in `SKILL.md`), each part covers Stages 1–4 for its slice plus a focused lab/checkpoint from Stage 5; full cross-provider and reference tables go in the final part.

**Checkpoint rule:** place 3–4 short `Checkpoint` boxes at natural transitions (after the mental model, after core code, and after cross-provider/production nuances). Each checkpoint poses one realistic prediction, spot-the-bug, or engineering trade-off question; Islam answers first (sometimes imperfectly), and the verification sits inside `<details class="disclosure">` in HTML.

---

## Stage 1 · الصدمة والمشكلة (Problem & Intuition Hook — Zero Code)

- Open with a concrete real-world scenario (cost leak, failure, latency, or broken workflow) — no CLI commands or parameter walls yet.
- State briefly where Islam starts (from `learner-state.md`) and what new language + domain tools he will gain.
- Let Islam propose the **smart, intuitive beginner solution** that happens to fail in reality (e.g. "send it once in the morning so the server remembers it").
- Alaa diagnoses why that intuition clashes with how the system actually works, setting up the mental model.

## Stage 2 · النموذج الذهني البصري (Visual Mental Model — Before Python Syntax)

- Explain how the system works under the hood using a concrete everyday analogy + visual flow/comparison/timeline diagrams.
- Let Islam deduce the golden rule himself from the visual trace.
- Introduce **only the 2–3 core numbers/constraints** needed to reason about the feature (save full pricing/provider matrices for Stage 6).
- End with a short **Checkpoint** testing the mental model.

## Stage 3 · البناء التدريجي للكود الأساسي (Incremental Core Code — Just-in-Time Python)

Build the main working solution in 2–4 small scenes. Introduce each Python construct **at the exact moment a real problem in the code requires it**:

### Scene pattern

1. **Goal / naive attempt:** Islam suggests or writes the obvious beginner version.
2. **Diagnostic question:** Alaa asks what happens at runtime, on Windows/production, on `None`, or at scale.
3. **Clean code block:** focused snippet (runnable or clearly marked `illustrative`).
4. **Dialogue + execution trace:** explain new syntax on first appearance, trace values and runtime types left-to-right, and test predictions.
5. **Contrast with the silent/runtime failure:** show the broken version (either a real traceback read bottom-up, or a silent logic/cost bug that raises no exception) so Islam learns *how to diagnose*, not just copy.
6. **One reusable rule** + a **Checkpoint** at the end of the stage.

## Stage 4 · النقل لمشروع إنتاجي والمراجعة العكسية (Production Integration & Reverse Code Review)

- Assemble the concept into a realistic function/module (e.g. `def ...(...) -> dict:`) with clean inputs, safe defaults, and structured return values instead of bare `print()`.
- **Reverse Code Review:** Alaa hands the mic to Islam — Islam traces the full function from input to `return`, states runtime types, and spots subtle production edge cases (e.g. fallback values masking missing telemetry, `None` checks). Alaa refines only what remains.

## Stage 5 · المختبر العملي والتشغيل والتمرين (Hands-On Lab, CLI & Practice)

Now that every concept and counter has meaning in Islam's head, move to hands-on execution and testing:

1. **Environment & CLI run:** terminal setup (Mac/Linux & Windows, env vars for secrets) and running the script modes.
2. **Offline Python lab & edge-case verification:** small 100% runnable local experiments that verify behavior, test boundary/error inputs (e.g. `ZeroDivisionError`, `None`, empty input), and check real engineering math (e.g. token hit % vs actual dollar savings %). Walk through every lab function line-by-line in human dialogue — never leave lab or terminal blocks undiscussed.
3. **Failure & Traceback Reading Scene:** show real multi-line Python tracebacks (e.g. `FileNotFoundError`, missing API key `ValueError`, `TypeError`, `AttributeError`, `UnicodeDecodeError`) and teach Islam how to read a traceback from the **last line up** (exception type → message → file & line → offending expression), plus retryable (`429`/`503`) vs non-retryable (`400`/`401`) API errors.
4. **Practice & transfer:**
   - Broken real-world code from a teammate to diagnose and fix (progressive hints + diff solution hidden in `<details>`).
   - Quick self-check questions (answers hidden in `<details>`).
   - Blank-page transfer challenge in a slightly different scenario.

## Stage 6 · التوسّع والمرجع الهندسي (Engineering Reference & Ecosystem)

Place broad comparisons and lookup tables at the end so they enrich the learner without interrupting initial comprehension:

- Engineering decision tree + myths vs reality + connection map to other lessons in the series.
- Cross-provider comparison ("same concept, different names", e.g. Gemini vs OpenAI vs OpenRouter/Anthropic) with concise code blocks **and** dialogue comparing SDK object dot-access vs nested `list`/`dict` indexing and billing trade-offs.
- Verified pricing/limits table with official doc links, real-world traps & war stories, quick troubleshooting table, glossary of terms actually used, and the complete cleaned script with full dialogue on its entry-point/CLI routing (`argparse`, `if __name__ == "__main__":`, lazy imports/client creation).

## After the lesson body · Review Report & Learner State

In HTML, place inside `<footer class="lesson-footer"><details class="disclosure">...</details></footer>` (or at the end of Markdown):

- Code verification status: what actually ran (with Python/SDK versions) vs what is `illustrative`.
- Official documentation verification summary.
- Checklist items consciously skipped, with reasons.
- Link/summary of the updated `learner-state.md`.

## Formatting defaults

- Show code before dissecting its exact runtime behavior, or let Islam propose a short attempt first.
- Distinguish Terminal, Python, Output, and Error blocks visually.
- Use diffs instead of repeating long files for two-line fixes.
- Hide hints, exercise solutions, checkpoint verifications, and full reference scripts behind `<details class="disclosure">` in HTML (see `references/html-design-system.md`).
- Never emit mechanical line-by-line AST blocks (`.dxchapter` / `.dxline` / `.pairs`).
