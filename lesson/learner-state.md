# Learner State — سلسلة AI APIs · Gemini أولاً

## Course

- **Course name:** سلسلة AI APIs · Gemini أولاً
- **Language / main libraries:** Python 3.14, `google-genai` 1.73+ (Interactions API)
- **Last updated after lesson:** L02 · Structured Outputs (`2026-12-06`)

## Lessons completed

| # | Lesson title | Main project / script | Date |
|---|---|---|---|
| 01 | Function Calling *(full reference edition)* | `01-function-calling.py` / `step01_lookup_notes.py` | 2026-12-06 |
| 02 | Structured Outputs *(full reference edition)* | `02-structured-outputs.py` / `Ticket` & `QuizCard` | 2026-12-06 |
| 04 | Prompt Caching *(revised earlier as reference template)* | `04-prompt-caching.py` / `step04_cached_syllabus.py` | 2026-12-06 |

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

## Open gaps / next lesson (L03 · Streaming / Responses / Multimodal) should cover

- Streaming structured outputs (`stream=True`, `step.delta`) and accumulating partial JSON / text events cleanly.
- Combining `Function Calling` (L01) + `Structured Outputs` (L02) in multi-step pipelines.
- Writing `.strip()` normalization helpers / Pydantic `@field_validator` when ready.
