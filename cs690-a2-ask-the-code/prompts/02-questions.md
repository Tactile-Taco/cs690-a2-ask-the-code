# 02 — Checkpoint 2: approved questions, freeze, ledger entry 2

Student instruction, 2026-12-13, verbatim:

> Phase 2 checkpoint 2, mine: I read the ten proposed questions in ../../drafts/questions.md
> and approve all ten. Keep them exactly as drafted. Verbatim text:
>
> "Keep all ten as drafted: each expected_function owns the behaviour being asked about, and
> q10 stays unanswerable."
>
> Now mechanically (without retyping), write the fenced JSON block in that file to
> questions/questions.json and validate it using python -m json.tool. Ensure it has ten
> objects with ids q01-q10 inclusive, exactly one expected_file is null, and no two questions
> have the same text. Print the id to expected_function table and the result of the JSON
> validation.
>
> Then, with the message "Freeze my questions", commit, get the short SHA, and tag
> a2-frozen-questions. The NotImplementedError from the questions test is because split_corpus
> is unimplemented; that's expected until the next phase.
>
> Then append Entry 2 to LEDGER.md and create prompts/02-questions.md with the text you just
> received. This is my text for entry 2:
>
> "I checked every expected_function against the corpus myself: api.request owns the Session
> lifecycle, __setitem__ stores the lowercased key and keeps the original spelling,
> rebuild_auth (not should_strip_auth) deletes Authorization, rebuild_method holds the
> 301/302/303 rules, get_encoding_from_headers has the charset precedence, proxy_headers
> builds Proxy-Authorization, prepare_url raises MissingSchema/InvalidURL, build_digest_header
> defaults to MD5 and maps SHA to SHA-1, and super_len subtracts tell(); q10 is the
> deliberate no-answer question."
>
> Put commands and results under checks. Report SHA, tag, and JSON validation output.

Commands run:

```bash
awk '/^```json$/{f=1;next} f&&/^```$/{exit} f{print}' ../../drafts/questions.md > questions/questions.json
python -m json.tool questions/questions.json
```

Validation: `json.tool: valid`; 10 objects, ids `q01`–`q10`, one null `expected_file`
(`q10`), 10 unique question texts. Freeze commit `0d1c827` ("Freeze my questions"),
tag `a2-frozen-questions`.
