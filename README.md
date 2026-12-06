# سلسلة AI APIs · Gemini أولاً (حوار علاء وإسلام)

مجموعة دروس برمجة وAI APIs مكتوبة بالعامية المصرية الاحترافية كجلسات مِنتور عملية بين **علاء** (سينيور مهندس برمجيات) و**إسلام** (جونيور بيتعلّم بايثون والـ AI APIs خطوة بخطوة)، مبنية بـ skill مخصصة [`beginner-dialogue-lesson`](SKILL.md).

## الدروس المتاحة (النسخة المرجعية المنقّحة)

| # | الدرس | الملف التفاعلي | المرجع المباشر |
|---|---|---|---|
| 01 | **Function Calling** — الموديل والجرسون والمطبخ | [`01-function-calling.html`](lesson/01-function-calling.html) | [صفحة الفهرس الحية](https://eslammohamed-1.github.io/ai-apis-dialogue-lessons/) |
| 02 | **Structured Outputs** — ضمان الشكل وفحص المعنى | [`02-structured-outputs.html`](lesson/02-structured-outputs.html) | [صفحة الفهرس الحية](https://eslammohamed-1.github.io/ai-apis-dialogue-lessons/) |
| 03 | **Reasoning & Thinking** — المسودة المخفية وميزانية التوكنز | [`03-reasoning.html`](lesson/03-reasoning.html) | [صفحة الفهرس الحية](https://eslammohamed-1.github.io/ai-apis-dialogue-lessons/) |
| 04 | **Prompt Caching** — الثابت فوق والمتغيّر تحت | [`04-prompt-caching.html`](lesson/04-prompt-caching.html) | [صفحة الفهرس الحية](https://eslammohamed-1.github.io/ai-apis-dialogue-lessons/) |
| 05 | **Streaming** — إظهار الرد كلمة بكلمة | [`05-streaming.html`](lesson/05-streaming.html) | [صفحة الفهرس الحية](https://eslammohamed-1.github.io/ai-apis-dialogue-lessons/) |

- متابعة تقدّم المتعلّم عبر السلسلة: [`lesson/learner-state.md`](lesson/learner-state.md)

## بنية المستودع (Skill + Lessons)

```text
.
├── index.html                  # صفحة فهرس السلسلة (GitHub Pages)
├── SKILL.md                    # تعريف مهارة beginner-dialogue-lesson
├── references/                 # المعايير، قالب الـ 6 مراحل، نظام التصميم، قائمة المراجعة
├── assets/                     # الخطوط المضمّنة، التنسيقات، وسكربت التغليف wrap_html.py
├── agents/                     # بيانات الواجهة
└── lesson/
    ├── 01-function-calling.html
    ├── 02-structured-outputs.html
    ├── 03-reasoning.html
    ├── 04-prompt-caching.html
    ├── 05-streaming.html
    └── learner-state.md        # ذاكرة الكورس والمفاهيم المتعلّمة
```

## المعاينة المحلية

```sh
python3 -m http.server 8000
```

ثم افتح `http://localhost:8000` في المتصفح.
