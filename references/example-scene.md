# Example Scene — Gold Standard

This is a reference scene that shows the expected tone, rhythm, depth, and repetition control. **Match its quality; do not copy its topic, wording, or project** into other lessons.

- **Topic:** a JSON string vs a Python `dict` (`json.loads`, key access, `KeyError`, `.get()`).
- **Assumed learner state:** `print()`, `type()`, `str`, and assignment are *introduced*. `dict`, `import`, and exceptions are new.
- **Verification:** all code below was executed on CPython 3.14. Exact error wording can differ slightly between Python versions; the exception type does not.

---

### مشهد: الرد اللي شكله dict ومش dict

علاء: معاك رد جاي من API لنتيجة طالب. خده كده كأنه وصلك من السيرفر:

```python
response_text = '{"name": "Islam", "score": 87}'
print(response_text)
```

```text
{"name": "Islam", "score": 87}
```

علاء: عايز الدرجة بس. هتعمل إيه؟

إسلام: ده dict. يبقى `response_text["score"]` وخلاص.

علاء: قبل ما نشغّل، `response_text` نوعها إيه؟ مش شكلها، نوعها.

إسلام: هو فيه أقواس `{}` ومفتاح وقيمة… فأكيد dict.

علاء: طب جرّب `type()` اللي استخدمناها قبل كده.

```python
print(type(response_text))
```

```text
<class 'str'>
```

إسلام: استنى… `str`؟ بس الأقواس!

علاء: بص على أول السطر تاني. القيمة كلها محطوطة بين علامتين `' '`. أي حاجة بين علامات تنصيص هي نص، حتى لو جوّاها أقواس. السيرفر بيبعتلك **نص مكتوب بصيغة JSON**، مش object جاهز في Python.

إسلام: يعني لو جربت `["score"]` برضه؟

علاء: توقّع الأول، هيحصل إيه؟

إسلام: يمكن يطلعلي 87… أو error.

```python
print(response_text["score"])
```

```text
TypeError: string indices must be integers, not 'str'
```

علاء: نقرأها سوا. آخر سطر في الـ traceback هو المهم. أوله `TypeError`، ودي معناها إنك عملت عملية مش مناسبة لنوع القيمة. الرسالة بتقول: الـ string بيتوصل لعناصره بأرقام بس، يعني index زي `[0]`، وإنت بعتّ `'score'` وهو `str`.

إسلام: آه، فهو مش زعلان من كلمة score نفسها. زعلان إن النص بيتعامل بأرقام حروف، مش بأسماء.

علاء: بالظبط. وده سبب إن إجابتك صح: انت ربطت الـ error بنوع القيمة مش بالكلمة. فاحنا محتاجين نحوّل النص لـ dict حقيقي. Python جاية معاها module اسمه `json` بيعمل كده:

```python
import json

data = json.loads(response_text)
print(type(data))
```

```text
<class 'dict'>
```

علاء: سطر `import json` بيجيب الـ module ده للملف بتاعك. من غيره كلمة `json` مش معروفة. و`json.loads` معناها: من جوّه `json` هات الـ function اللي اسمها `loads` وشغّلها على النص. الـ s في آخرها هنا اختصار string، يعني "load from string".

إسلام: يعني `data` دلوقتي هي اللي ينفع معاها `["score"]`؟

علاء: انت قولي. ليه؟

إسلام: عشان نوعها بقى `dict`، والـ dict بيتوصل له بالـ key.

```python
print(data["score"])
print(type(data["score"]))
```

```text
87
<class 'int'>
```

علاء: لاحظ حاجة كمان: 87 رجعت `int` مش `"87"`. الـ JSON نفسه كان فيه رقم من غير تنصيص، فـ `json.loads` حوّله لرقم. ده مهم لو هتعمل حسابات بعدين.

| Step | Expression | Runtime type | ليه الخطوة اللي بعدها تنفع |
|---|---|---|---|
| 1 | `response_text` | `str` | نص بس، فـ `["score"]` مينفعش |
| 2 | `json.loads(response_text)` | `dict` | dict، فالـ key access ينفع |
| 3 | `data["score"]` | `int` | رقم، يتجمع ويتقارن |

#### تجربة خطأ واحدة

علاء: افترض السيرفر نسي يبعت التقدير. جرّب تجيب `grade`.

إسلام: هيطلع `None` غالباً؟

```python
print(data["grade"])
```

```text
KeyError: 'grade'
```

إسلام: لأ، طلع error. يعني الـ dict مش بيرجع حاجة فاضية لو المفتاح مش موجود؟

علاء: مع الأقواس `[]` لأ. بيرمي `KeyError` واسم المفتاح الناقص بيظهر في الرسالة. لو المفتاح ده **اختياري** في الرد، استخدم `.get()`:

```python
print(data.get("grade"))
print(data.get("grade", "N/A"))
```

```text
None
N/A
```

إسلام: يعني `[]` لما المفتاح لازم يكون موجود، و`.get()` لما ممكن يغيب؟

علاء: دي هي. ودي مش مجرد ستايل. لو `score` مطلوبة وغابت، الأحسن الـ error يظهر بدري وبوضوح بدل ما `None` تتسرب لحسابات بعدين وتبوظها في مكان تاني.

> **Senior note:** الرد الجاي من برّه البرنامج (API، ملف، مستخدم) يتعامل على إنه نص لحد ما تعمله parse. وبعد الـ parse، فرّق بين الحقول **المطلوبة** (`[]`، وسيب الـ error يظهر أو اعمل validate) والحقول **الاختيارية** (`.get()` بقيمة افتراضية واضحة). وفي production، لو النص نفسه مش JSON سليم، `json.loads` هترمي `json.JSONDecodeError`. ودي هنتعامل معاها في مشهد الـ errors.

**Rule:** النوع بيحدد طريقة الوصول، والشكل اللي بيتطبع مبيحددش النوع. اتأكد بـ `type()`.

#### Checkpoint

علاء: من غير ما تشغّل: لو عملت `print(data)` هيطلع إيه بالظبط؟

إسلام: نفس النص بتاع الأول… `{"name": "Islam", "score": 87}`.

```python
print(data)
```

```text
{'name': 'Islam', 'score': 87}
```

إسلام: علامات التنصيص بقت مفردة!

علاء: عشان دلوقتي Python بتطبع **dict بتاعها** بطريقتها، مش النص الأصلي. وده دليل تاني إن الشكل اللي بيظهر في الطباعة مش هو الحقيقة. اللي بيقولك النوع هو `type()`.

---

## Why this scene works (notes for the model — do not include in lessons)

- **Opens with a real task and a plausible wrong belief** ("ده dict") instead of a definition.
- **Alaa asks before telling:** type question → prediction → run → read the output together.
- **One main error at a time:** `TypeError` first, then `KeyError` in a separate experiment.
- **The traceback is read, not just fixed:** last line, exception type, message meaning.
- **New syntax is explained at first appearance** (`import`, `module.function`, `loads`). `type()` is not re-explained because it was *introduced* earlier, so Islam just recalls it.
- **Islam restates the model in his own words** and is sometimes wrong (`None` guess), and the wrong guess teaches something.
- **Praise is specific** ("إجابتك صح لأنك ربطت الـ error بنوع القيمة").
- **Beginner first, then a senior note** that is separate and short.
- **Ends with one reusable rule plus a checkpoint** that adds a new layer (repr vs JSON) instead of repeating.
- **Turn length varies:** short turns for reasoning, and one longer turn when connecting `import` + `module.function`.
- **Outputs are real**, and there's a note about version-dependent wording.
