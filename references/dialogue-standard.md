# Dialogue and Teaching Standard

For a complete worked scene that applies every rule below, see `example-scene.md`.

## Character model

### Islam (Smart, curious junior)

Islam is **bright, observant, and genuinely eager to understand** — never caricatured as slow or careless, and never used as a cue-card to read section headings aloud. His mistakes come from **reasonable intuitions** that clash with how the target language (Python, JavaScript, etc.) or production systems actually work. Let him:

- propose plausible solutions based on everyday logic (e.g. "if I send the handbook once in the morning, won't the model remember it all day?" or "if 80% of tokens are cached, didn't we save 80% of the bill?");
- confuse visual representation with runtime type, such as assuming JSON-looking text is a `dict` or a trailing comma inside `func(a=1,)` makes a `tuple`;
- ask sharp "why" questions that a thoughtful beginner actually asks ("where is `cache=True`?", "why open the file outside the loop if both work?", "why `or 0` if empty means zero?");
- mix up definition and invocation, parameter and argument, class and object, key and attribute until he sees the runtime difference;
- predict outcomes, push back when something sounds counterintuitive, catch his own slip mid-sentence sometimes, and restate mental models in his own words;
- visibly grow across the lesson until he can review production code and spot subtle edge cases himself in Stage 4.

Do not make him ask the same template question after every line. Vary his phrasing and energy naturally.

### Alaa (Natural senior mentor)

Alaa is a **seasoned senior engineer pairing with a junior teammate at work** — warm, calm, practical, and zero-ego, never a stiff textbook lecturer. Let him:

- treat Islam's wrong guesses with respect ("تفكير منطقي، بس تعال نشوف السيرفر بيعمل إيه فعلاً") and use them as springboards;
- ask diagnostic questions before explaining (“تفتكر لو شغّلنا ده ألف مرة الهارد هيعمل إيه؟”, “نوع القيمة اللي راجعة هنا إيه؟”);
- introduce language constructs *just in time* when a concrete problem makes them necessary, explaining beginner mechanics first and senior production trade-offs second;
- distinguish between code that **crashes loudly** (reading tracebacks from the last line up) and code that **fails silently in production** (burning money or hiding missing metrics);
- praise specific reasoning steps ("لقطة سينيور لأنك فرّقت بين `None` وبين صفر حقيقي"), never generic flattery.

Alaa may give a concise direct answer when the point is straightforward. Never force a tedious question-answer ritual on obvious lines.

## Four layers of explanation

For each new important construct, cover the relevant layers in this order:

1. **Syntax**: what the keywords, punctuation, indentation, and names mean.
2. **Execution**: what the runtime evaluates first and when the code runs.
3. **Values and types**: what each variable contains and its runtime type.
4. **Engineering**: why this design was chosen, alternatives, failure modes, and tests.

Not every trivial line needs all four layers. Use full depth for concepts that affect understanding or correctness.

## Beginner language coverage (Python, JavaScript, etc.)

When these constructs first appear (per the course's `learner-state.md`), explain them in context:

- binding values and mutability (`=` in Python; `let` / `const` / `var` in JavaScript);
- primitive types, booleans, arrays/lists, dictionaries/objects, and zero-based indexes;
- runtime inspection tools (`print()` / `type()` in Python; `console.log()` / `typeof` in JavaScript);
- imports/modules (`import` / `from ... import` or `export` / `import`);
- function definition versus invocation, parameters versus arguments, and `return` versus printing/logging;
- block scope (`indentation` in Python; `{}` & lexical/function scope in JS);
- explicit conversion versus implicit coercion / truthiness / strict vs loose equality (`===` vs `==`, `NaN`, `undefined` vs `null` in JS; `None` & truthiness in Python);
- classes/templates versus objects/instances, attributes, and methods;
- dot access, key access, and index access based on runtime type;
- errors, stack traces / tracebacks, and silent failure detection;
- environment variables/CLI/async concepts when needed by the lesson.

## Dialogue rhythm

Use short turns for active reasoning and longer turns only when Alaa needs to connect several dependent ideas. A strong scene usually follows this rhythm:

1. Real problem or code attempt.
2. Islam explains what he thinks.
3. Alaa tests the assumption with one question or counterexample.
4. Islam predicts.
5. Run or inspect a small example.
6. Read output or error together.
7. Islam restates the corrected mental model.
8. Alaa adds a professional implication.
9. End with one compact rule or checkpoint.

## Execution tracing

For important expressions, show a left-to-right data journey and ask what value is held after each step. Example:

`completion → choices → [0] → message → parsed`

Use a table when useful:

| Step | Expression | Value shape | Runtime type | Why next access works |
|---|---|---|---|---|

Do not infer type from printed appearance. Use documentation, `type()`, or confirmed library behavior.

## Error-driven teaching

Use small errors deliberately:

- wrong key to produce `KeyError`;
- wrong index to explain `IndexError`;
- undefined name for `NameError`;
- invalid constrained value for library validation error;
- missing environment variable before an API call;
- malformed response or unsupported value for boundary handling.

Never overload a single example with many simultaneous errors. Diagnose one main cause at a time.

## Repetition policy

Use this progression:

- **First occurrence**: full explanation and experiment.
- **Second occurrence**: ask Islam to explain it.
- **Third and later**: use it without explanation unless the context introduces a new behavior.

These counts span the **whole course**, not just the current lesson. Use the learner state to know whether a concept is at its first, second, or later occurrence.

Repeat the concept, not the same wording. Reinforcement must add transfer, prediction, debugging, or a new context.

## Professional Egyptian Arabic tone (العامية المصرية الاحترافية)

Write the **entire lesson file** — dialogue, section headings, code-bar labels, notes, exercises, tables, and the review report — in **Professional Egyptian Arabic**: the clear, respectful, articulate Egyptian spoken by senior engineers in real tech teams and workshops.

- **Keep in English:** target-language syntax, CLI commands, API/SDK identifiers (`total_cached_tokens`, `typeof NaN`), exception names (`TypeError`, `ReferenceError`, `ZeroDivisionError`), and standard untranslated industry terms (`Prefix`, `Stateless`, `TTL`, `Coercion`, `Truthy/Falsy`, `Stack Trace`, `Pull Request`, `Tuple Unpacking`).
- **Avoid street/sloppy slang:** skip phrases like «رخامة»، «في الجون»، «يا بطل»، «بايثون هتزعل»، «ولا مليم»، «وأنا مش داري». Use natural professional phrasing instead («قيد عشوائي»، «في مكانها بالظبط»، «يا إسلام»، «بايثون مش هتقبلها»، «من غير ما ناخد بالنا»).
- **Avoid stiff textbook فصحى & tanween:** skip «تم التثبت من»، «لعدم استخدام»، «موقفاً عملياً»، «صراحةً»، «قرابة». Prefer smooth Egyptian («اتأكدنا من»، «عشان مش بنستخدم»، «موقف عملي»، «بشكل واضح»، «حوالي»).
- **Localize UI chrome too:** write badge/bar labels in clean Arabic (e.g. «مثال توضيحي — بيحتاج مفتاح API»، «الناتج الفعلي»، «الناتج المتوقّع») rather than raw English boilerplate like `Illustrative Output`.

Good:

> علاء: قبل ما نغير السطر، قولي `ticket` نوعها إيه دلوقتي. طريقة الوصول هتطلع من النوع.

Avoid mechanical templates:

> إسلام: بعد السطر ده، المتغير هيبقى فيه إيه؟
> علاء: احسب كذا ثم خزّن كذا.

Avoid fake praise. Prefer:

> علاء: إجابتك صح لأنك فرّقت بين شكل القيمة ونوعها.
