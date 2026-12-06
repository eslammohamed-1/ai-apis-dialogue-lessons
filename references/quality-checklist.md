# Quality Checklist

Review the complete lesson before delivery. Go through this list explicitly, chapter by chapter, and fix failures. Record any item you deliberately skip in the review report.

## Course memory

- [ ] Islam's starting knowledge matches the learner state (no re-teaching mastered concepts, no assuming untaught ones).
- [ ] `introduced` concepts are recalled or applied by Islam, not fully re-explained.
- [ ] The updated learner state is produced, and level upgrades are justified by what actually happened in the lesson.
- [ ] Previously logged misconceptions are revisited when relevant.

## Length and structure

- [ ] Follows the 6-stage arc: Problem Hook (no code/CLI dump) → Visual Mental Model → Incremental Core Code → Production Function & Reverse Review → Hands-On Lab/CLI & Practice → Engineering Reference & Cross-Provider Comparison.
- [ ] New-concept count fits one lesson, or the lesson is split into parts with a stated plan.
- [ ] Quality and depth in the last stages match the first stages.
- [ ] Checkpoints appear at key stage transitions and add a new angle.

## Coverage

- [ ] Every source concept appears in the lesson or is explicitly flagged as excluded.
- [ ] Every programming construct needed by the code is taught in dialogue before or at first use — never skimmed in a one-line note (`import` vs `from ... import`, Class vs Object `()`, `__file__`/`__name__`, file handle `f` vs `f.read()`, `\n`, indentation, `def` parameters vs arguments, `return` vs `print`, dot vs `[]`, CLI flags/env vars, `argparse`).
- [ ] Zero "silent" code or CLI blocks: every Python, Terminal, cross-provider, and lab block is unpacked in dialogue between Alaa and Islam.
- [ ] Includes a real multi-line Python Traceback reading walkthrough (bottom-up diagnosis) plus retryable vs non-retryable service errors.
- [ ] The advanced topic and language fundamentals progress together.
- [ ] Full code is explainable from earlier scenes.

## Character realism

- [ ] Islam makes plausible beginner mistakes.
- [ ] Islam's questions vary and are not repetitive templates.
- [ ] Islam restates key mental models in his own words.
- [ ] Islam demonstrates clear growth near the end.
- [ ] Alaa asks diagnostic questions instead of lecturing continuously.
- [ ] Alaa is technically precise and acknowledges version-dependent details.

## Explanation quality

- [ ] New syntax is explained at first appearance.
- [ ] Important code includes execution order, current values, and runtime types.
- [ ] Definition versus invocation is clear.
- [ ] Printing versus returning is clear where relevant.
- [ ] Dict/list/object access is derived from type, not memorized.
- [ ] Errors are read and diagnosed, not merely patched.
- [ ] Simplifications remain technically true.

## Repetition control

- [ ] No concept receives the same full explanation twice.
- [ ] Repetition requires a new context, transfer task, prediction, or debugging step.
- [ ] Closing brackets and obvious syntax are not repeatedly narrated.
- [ ] Dialogue does not duplicate a prose section immediately afterward.

## Professional depth

- [ ] Input validation and boundary failures are covered.
- [ ] Secrets and personal data are handled safely when relevant.
- [ ] Testing includes happy and failure paths.
- [ ] Production notes are separated from beginner explanation.
- [ ] Costs, limits, retries, compatibility, and observability are included when relevant.
- [ ] Runnable code was actually executed when a tool was available, and the outputs/errors shown match the real run.
- [ ] Code that couldn't run (network, paid API, secrets) is labeled `illustrative — not executed`.
- [ ] Version-dependent output (error wording, SDK fields) is flagged.

## Delivery

- [ ] The artifact has a navigable structure.
- [ ] Code language labels are correct.
- [ ] Solutions are separated from exercises.
- [ ] The final checklist is actionable.
- [ ] The entire file (headings, dialogue, badges, notes, exercises, review report) uses **Professional Egyptian Arabic** — zero street slang, zero stiff textbook فصحى/tanween, and English technical terms preserved cleanly.
- [ ] Tone, rhythm, and depth are comparable to `example-scene.md`.
- [ ] HTML output uses `references/html-design-system.md` (RTL prose, LTR code, collapsible `<details>` solutions, and zero mechanical `.dxline`/`.pairs` blocks).
- [ ] A review report follows the lesson.
