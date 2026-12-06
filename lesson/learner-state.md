# Learner State — سلسلة AI APIs · Gemini أولاً

## Course

- **Course name:** سلسلة AI APIs · Gemini أولاً
- **Language / main libraries:** Python 3.14, `google-genai` 1.73+ (Interactions API)
- **Last updated after lesson:** L05 · Streaming (`2026-12-06`)

## Lessons completed

| # | Lesson title | Main project / script | Date |
|---|---|---|---|
| 01 | Function Calling *(full reference edition)* | `01-function-calling.py` / `step01_lookup_notes.py` | 2026-12-06 |
| 02 | Structured Outputs *(full reference edition)* | `02-structured-outputs.py` / `Ticket` & `QuizCard` | 2026-12-06 |
| 03 | Reasoning & Thinking *(full reference edition)* | `03-reasoning.py` / `answer_student` | 2026-12-06 |
| 04 | Prompt Caching *(revised earlier as reference template)* | `04-prompt-caching.py` / `step04_cached_syllabus.py` | 2026-12-06 |
| 05 | Streaming *(full reference edition)* | `05-streaming.py` / `stream_explanation` | 2026-12-06 |

## Concept ledger

### Language fundamentals

| Concept | Level | First taught in | Notes |
|---|---|---|---|
| assignment `=`, `print()`, `type()` | practiced | L01 | Verified `dict`, `str`, `FunctionCallStep` |
| `import json` vs `from ... import ...` & lazy imports | introduced | L01 | Why imports inside functions let `local` run offline |
| Class (`Client`) vs Object/Instance (`client = genai.Client()`) | introduced | L01 | Blueprint vs instance; env var check without network call |
| `dict` (`{"k": v}`), `.get(k, default)` vs `[]` (`KeyError`) | practiced | L01 | Applied in `lookup_order` & `NOTES_DB.get` |
| `list` (`[...]`), zero-based indexing (`[0]`), & `.append()` | practiced | L01 | `tools=[...]`, `results.append(...)`, OpenRouter `choices[0]` |
| `def` (definition vs call, parameters vs arguments), indentation | introduced | L01 | `lookup_order(order_id)` & `ask_tutor(question: str) -> str` |
| `return` vs `print()` & type hints (`: str -> str`) | practiced | L01 | Returning dicts/strings cleanly to callers |
| `**` dictionary unpacking (in calls `fn(**args)` & dict merge `{**d, ...}`) | introduced | L01 | Mismatched key -> `TypeError`; JSON `str` -> `TypeError` |
| `next((s for ...), None)` vs explicit `for`/`break` & `StopIteration` | introduced | L01 | Safe `None` default when model replies with plain text |
| List comprehension (`[s for s in steps if ...]`) & `if not calls:` | introduced | L01 | Empty list is falsy; handles parallel tool calls |
| `lambda` & Dispatch Table (`TOOLS = {...}`) + `A if cond else B` | introduced | L01 | Avoids `if/elif` chains; guards unknown tool names |
| `json.dumps(..., ensure_ascii=False)` & `json.loads()` | introduced | L01 | Saves tokens on Arabic (`\uXXXX`); parses OpenAI/OpenRouter args |
| Reading Python Tracebacks bottom-up | introduced | L01 | `KeyError`, `StopIteration`, `TypeError` (`**`), `ValueError` (no API key) |
| CLI `venv`, `-m pip`, `export` vs `$env:`, `argparse`, `__main__` | practiced | L01 | Function dispatch dict `{"local": local, ...}[mode]()` (reused in L02) |
| Class inheritance `class Ticket(BaseModel):`, `Field(description=...)` | introduced | L02 | Extending `BaseModel` blueprint + sending descriptions in schema |
| Union types (`str \| None`), `Literal[...]`, `list[str]` | introduced | L02 | Case-sensitive `enum` values + keeping nullable keys inside `required` |
| Chained comparison (`1 <= x <= 5`), `or`, `len()`, `in` / `not in` | introduced | L02 | Range checks, choice counts, `"order_id" in ticket` vs `.get()` |
| `raise ValueError(...)` & `try / except (ValidationError, ValueError) as exc:` | introduced | L02 | Fail-fast domain guards + graceful queue handling in production |
| `elif` branch + `.model_json_schema()`, `.model_validate_json()`, `.model_dump_json()` | introduced | L02 | Pydantic v2 serialize/validate round-trip + reading Pydantic Tracebacks |
| `tuple` `(...)`, tuple unpacking `for a, b, c in ...:` | introduced | L03 | Fixed position candidates vs mutable lists |
| `set` `{...}` / `set(...)`, `len(set(...))`, `!=`, `and`, `{}` vs `set()` | introduced | L03 | Detecting duplicate assignments automatically |
| Inline conditional (`A if cond else B`), short-circuit `or []` / `or 0`, default param `= "quick"` | introduced | L03 | Protecting `for` loops against `TypeError: 'NoneType' object is not iterable` |
| Dynamic dict assignment (`cfg[k] = v`) & `raise RuntimeError(...)` | introduced | L03 | Injecting `thinking_summaries` only for `"proof"` mode; failing loudly on `incomplete` |
| `Iterator` (`stream`), `print(..., end="", flush=True)` (Line Buffering) | introduced | L05 | Bypassing terminal line buffering for instant word-by-word rendering |
| `parts.append()`, `"".join(parts)`, multi-assignment (`a, b = ...`), `break`, `chunks + ending` | introduced | L05 | Efficient chunk assembly vs immutable `+=` and `.strip()` word-merging traps |

### Domain / AI API concepts

| Concept | Level | First taught in | Notes |
|---|---|---|---|
| Function Calling 2-turn cycle ("Waiter & Kitchen") & security boundary | mastered | L01 | Model requests `function_call`, app validates & executes, returns `function_result` |
| Function declaration JSON Schema (`name`, `description`, `parameters`, `required`) | practiced | L01 | Model never sees function body; clear descriptions + examples matter |
| `call_id=call.id` & `previous_interaction_id=interaction.id` | mastered | L01 | Applied in Turn 2 and Karim's broken-code fix |
| Recommended tool limit (`10–20`), `tool_choice` (`auto`/`any`/`none`/`validated`) | introduced | L01 | Limits & decision tree |
| Parallel vs Compositional tool calling (`while` loop cap) | introduced | L01 | Covered in `ask_tutor` & Islam's reverse code review |
| Retryable (`429`/`503`) vs Non-Retryable (`400`/`401`/`403`) API errors | introduced | L01 | 2 turns = 2x quota calls per user question |
| Cross-provider differences (Gemini `dict` args vs OpenAI/OpenRouter JSON `str` + `tool_calls`) | practiced | L01 | Extended in L02 (`response_format` vs `responses.parse` vs `strict: True`) |
| Constrained Decoding (JSON Schema State Machine) & Shape ≠ Meaning | mastered | L02 | Schema guarantees syntax/types; app code validates logic/ranges (`QuizCard`, `Ticket`) |
| Interactions API May 2026 `response_format` (`"type": "text"`, `"mime_type": "application/json"`, `"schema"`) | mastered | L02 | Replaces standalone `response_mime_type`; verified against December 2026 docs |
| Gemini unsupported schema keywords (`minLength`, `maxLength`, `uniqueItems`) & `400 INVALID_ARGUMENT` | introduced | L02 | Stripped silently during server normalization; flatten schemas & validate in Python |
| Thinking / Reasoning (`thinking_level`, `thinking_summaries`, hidden scratchpad) | mastered | L03 | Controlling latency/accuracy across `low`/`medium`/`high` (+ `minimal`/`xhigh`) |
| Shared output cap (`max_output_tokens`) & `status == "incomplete"` + `total_thought_tokens` | mastered | L03 | Thought tokens billed at output rate; truncates answer if budget is choked |
| `interaction.steps` (`thought` vs `model_output`) & Stateful vs Stateless `Thought Signatures` | mastered | L03 | Automatic via `previous_interaction_id`; manual resend required when `store=False` |
| SSE Streaming (`stream=True`, TTFT, `step.delta`, `interaction.completed`, `error`) | mastered | L05 | Lowering Time To First Token (~1s); accumulating text (`usage` arrives only at completion, no `steps`) |
| Separating UI Display from DB Persistence & Combining Streams (`thought_summary`, `arguments_delta`, JSON) | mastered | L05 | Only save after `completed = True`; guard with `delta.type == "text"` against `AttributeError` |

## Misconceptions log

| Misconception | Seen in | Status |
|---|---|---|
| Thought stuffing entire database in prompt solves lookup | L01 | resolved in L01 (cost + Prompt Injection + no actions) |
| Thought model executes Python function directly | L01 | resolved in L01 |
| Confused `{"order_id": number}` with `{"order_id": "number"}` | L01 | resolved in L01 (`show_order` experiment) |
| Thought `call.arguments` is always a `dict` across providers | L01 | resolved in L01 (`json.loads` required on OpenAI/OpenRouter) |
| Thought JSON Schema guarantees domain correctness (`category`, `urgency`, `correct_index`) | L02 | resolved in L02 (Shape vs Meaning + `ValueError` checks) |
| Thought `"order_id": null`, missing key `{}`, and `""` behave the same | L02 | resolved in L02 (`in` operator vs `.get()` + `.strip()` check) |
| Assumed Gemini server enforces Pydantic `min_length` / `uniqueItems` | L02 | resolved in L02 (normalized/stripped by Gemini grammar engine) |
| Thought smaller `max_output_tokens` saves money safely on thinking models | L03 | resolved in L03 (causes `status="incomplete"` & still bills generated thoughts; lower `thinking_level` instead) |
| Thought `step.summary` is literal raw thinking and is always a `list` | L03 | resolved in L03 (`summary` is diagnostic and can be `None`; guard with `step.summary or []`) |
| Thought `thinking_summaries="none"` avoids thinking token charges | L03 | resolved in L03 (billed on `total_thought_tokens` at output rate regardless of summaries) |
| Thought Streaming makes generation cheaper/faster overall or sends full text in last delta / `completed` | L05 | resolved in L05 (improves TTFT only; accumulate deltas manually via `parts.append`) |
| Saved streamed text as soon as the `for` loop finished without checking `completed` | L05 | resolved in L05 (`completed` flag / `error` branch distinguishes display from persistence) |

## Open gaps / next lessons (L06 · Embeddings onward) should cover

- Embeddings, vector similarity, cosine distance, and semantic retrieval (`06-embeddings`).
- Context managers (`with`), `Path`, and cache economics covered in L04 (already revised).
- Combining `Function Calling` (L01) + `Structured Outputs` (L02) + `Reasoning` (L03) + `Prompt Caching` (L04) + `Streaming` (L05).
