# 05 — Checkpoint 5: five-part prompt and strict reply check

Student instruction, 2026-12-13, verbatim:

> Checkpoint 5 is yours. Go. A reply is valid only if it passes all five rules, or else log
> it as invalid. No retry, no repair. I accept your check order.
>
> One literal correction: rule 4's file is non-empty string, but rule 3 says answer cannot be
> empty or whitespace. So use isinstance(file, str) and not file.strip() for file. Keep rule
> 3's whitespace answer check.
>
> - Implement parse_reply
> - pytest tests/test_answer.py, must be 15 passed
> - pytest --ignore=tests/test_search_meaning.py, must be 41 passed
> - python -m askcode.run_eval --search words --context top3 --prompt five_part --dry-run, it
>   should print the first prompt, but send nothing; verify five labels, the code is numbered,
>   and the question comes last
> - commit askcode/answer.py with message "Strict reply check before trusting the model."
> - Write Entry 5 that covers both of the Step 4 files as well as prompts/05-step4.md. The
>   entry must contain this exact text as review: "Read every line. parse_reply strips one
>   optional ``` or ```json fence only when the first and last lines are fences, parses
>   exactly one object, requires exactly the three keys, rejects bool line numbers and line 0,
>   rejects a file with a null line and the reverse, and converts JSON errors to BadReply.
>   build_prompt_five_part keeps SYSTEM literal so it never varies with question or chunks; I
>   checked the example JSON is not one of my questions." In checks, put the four command
>   results from before. Also include the two SHAs as well as the first and last three lines
>   of the dry-run prompt.

Commands run:

```bash
source .venv/bin/activate
python -m pytest tests/test_answer.py -q
python -m pytest --ignore=tests/test_search_meaning.py -q
python -m askcode.run_eval --search words --context top3 --prompt five_part --dry-run
git add askcode/answer.py && git commit -m "Strict reply check before trusting the model."
```

Results:

```
15 passed in 0.02s
41 passed in 0.13s
Dry run: top3_words_five_part. Nothing is sent. Here is the prompt for q01:
```

First three prompt lines:

```
Goal:
Answer questions about the requests library using only the code shown in the user message.
(blank)
```

Last three prompt lines:

```
(blank)
Question:
When I call requests.get with only a URL, which function opens a Session, hands the request to it, and makes sure the session is closed afterwards?
```

Commits: `19bf52a` — `Five-part prompt with a stable system part.`; `e5b2954` —
`Strict reply check before trusting the model.`
