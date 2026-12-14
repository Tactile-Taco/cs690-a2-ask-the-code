# Provenance Ledger

Write one entry per reviewable change or experiment, when the work is done. Use exactly
the schema in HANDOUT.md. Put the prompts you typed into AI tools in `prompts/` and name
the file in the entry's `prompts` field.

## Worked example (not graded; leave it here and add your entries under "My entries")

This shows the level of detail expected. The commit SHAs, dates and numbers are made up.

```
## Entry 2
artifact:  askcode/split.py at commit 3f2a9c1
tool:      GitHub Copilot Chat in VS Code, model Claude Haiku 4.5, 2026-09-22
prompts:   asked for an ast loop that returns methods with class-qualified names;
           prompts/split-01.md
review:    read every line; rejected its use of ast.walk, which also returned nested
           functions and broke rule 1; rewrote the loop over tree.body and class bodies
           myself; kept its decorator handling after checking it against rule 3
checks:    pytest tests/test_split.py: 8 passed
evidence:  HANDOUT Step 2, split.py docstring rules 1 to 6
risk:      I did not test a file with Windows line endings

## Entry 5
artifact:  results/top3_words_five_part.csv at commit 8d41e07
tool:      askcode run_eval, anthropic claude-haiku-4-5-20251001, 2026-09-23
prompts:   the five-part prompt in askcode/prompt.py at commit 8d41e07;
           prompts/five-part-v1.md
review:    read all ten replies and marked the correct column against questions.json
checks:    python -m askcode.run_eval --search words --context top3 --prompt five_part:
           valid JSON 10 of 10, right place 6 of 10
evidence:  HANDOUT Step 5
risk:      one run only; a fresh run may answer differently
dataset:   questions/questions.json at commit 51c0e2a; corpus requests v2.32.3
result:    correct 6 of 10, 24,113 input tokens; results/top3_words_five_part.csv
changed:   two misses were retrieval failures, so I looked at why word search missed
           them before touching the prompt
```

## My entries

## Entry 1
artifact:  .env in work/cs690-a2-ask-the-code/ (untracked, gitignored): provider openai
           (OpenAI-compatible via the Bifrost endpoint), AI_MODEL opencode-go/deepseek-v4.1-flash,
           PRICE_INPUT_PER_MTOK=0.15 and PRICE_OUTPUT_PER_MTOK=0.60
tool:      opencode v19.6.0, agentic editor, model DeepSeek V4.1 Flash (opencode-go),
           2026-12-13; askcode.check_setup against the OpenAI-compatible Bifrost endpoint.
prompts:   the student's Gate 1 instruction, recorded verbatim in prompts/01-setup.md
review:    I opened opencode's model page and recorded input and output prices for the model
           I opened and selected. I kept .env as it was, and gitignored before putting the
           api key in. I checked setup output, line by line.
checks:    source .venv/bin/activate && python -m askcode.check_setup: "All checks passed."
           (Python 3.12.12, corpus 18 files / 5,642 lines, AI call replied "ok" 37 in / 13 out,
           embedding model BAAI/bge-small-en-v1.5); git status: clean, .env untracked and
           matched by .gitignore
evidence:  HANDOUT Step 0; README.md Setup steps 4 to 5
risk:      The page shows a promotional price and list price side by side. I only took a note
           of what I was told to use.

## Entry 2
artifact:  questions/questions.json at commit 0d1c827, tagged a2-frozen-questions
tool:      opencode v19.6.0 agentic editor and model DeepSeek V4.1 Flash. Date: 2026-12-13.
prompts:   the student's checkpoint 2 instruction, recorded verbatim in prompts/02-questions.md
review:    I checked every expected_function against the corpus myself: api.request owns the
           Session lifecycle, __setitem__ stores the lowercased key and keeps the original
           spelling, rebuild_auth (not should_strip_auth) deletes Authorization, rebuild_method
           holds the 301/302/303 rules, get_encoding_from_headers has the charset precedence,
           proxy_headers builds Proxy-Authorization, prepare_url raises
           MissingSchema/InvalidURL, build_digest_header defaults to MD5 and maps SHA to SHA-1,
           and super_len subtracts tell(); q10 is the deliberate no-answer question.
checks:    awk '/^```json$/{f=1;next} f&&/^```$/{exit} f{print}' ../../drafts/questions.md >
           questions/questions.json (mechanical copy of the fenced block, no retyping);
           python -m json.tool questions/questions.json: valid; JSON checks: 10 objects,
           ids q01-q10 inclusive, exactly one expected_file null (q10), 10 unique question
           texts; git commit "Freeze my questions" -> 0d1c827, tag a2-frozen-questions on
           that commit; pytest tests/test_questions.py -> 4 passed after the splitter landed
           at 5ccfca4.
evidence:  HANDOUT Step 1; the approved ten-question draft in ../../drafts/questions.md
risk:      I approved the set by reading the draft's justifications; the function names cannot
           be fully checked until split_corpus exists, so a splitter bug could still surface
           a bad expected_function before the results commit (editable until then).

## Entry 3
artifact:  askcode/split.py at commit 5ccfca4
tool:      opencode v19.6.0 agentic editor, model DeepSeek V4.1 Flash (opencode-go) 2026-12-13
prompts:   the student's checkpoint 3 instruction, recorded verbatim in prompts/03-split.md
review:    Read every line. The traversal is tree.body plus class bodies only, so the seven
           defs nested in functions and the three under module-level if/try blocks are
           excluded; that is where 230 comes from. Decorator start is the minimum decorator
           line, text is split on newline, paths use as_posix, and split_corpus sorts by
           relative path.
checks:    python -m pytest tests/test_split.py -q: 8 passed in 0.08s; split_corpus(CORPUS_DIR)
           -> 230 chunks; SessionRedirectMixin.should_strip_auth found once at sessions.py
           start_line 127, end_line 157, first line
           '    def should_strip_auth(self, old_url, new_url):'; python -m pytest
           tests/test_questions.py -q: 4 passed in 0.04s; git commit "Split the corpus into
           function chunks" -> 5ccfca4 (split.py only, 38 insertions / 2 deletions).
evidence:  HANDOUT Step 2; the six rules in the askcode/split.py docstring; tests/test_split.py
risk:      I did not test a Windows-line-ending file or a file with a syntax error; a single
           unparseable file would abort split_corpus, and neither case exists in the corpus.

## Entry 4
artifact:  askcode/search_words.py and results/retrieval_words.csv at commit 44bf6ca;
           word search found the right function in the top 3 for 7 of 9 answerable questions
tool:      askcode run_eval, openai opencode-go/deepseek-v4.1-flash, 2026-12-13
prompts:   the student's checkpoint 4 instruction, recorded verbatim in prompts/04-search-words.md
review:    Read every line and checked each rule against the docstring: question word set minus
           STOPWORDS, chunk word set from name plus text, df over those sets, log(N/df), round
           to 6 places, keep only scores above zero, stable sort so ties stay in input order,
           and empty question or empty chunk list gives an empty list. No changes were needed.
checks:    python -m pytest tests/test_search_words.py -q: 7 passed in 0.04s;
           python -m askcode.run_eval --search words --no-ai: "Right function in the top 3:
           7 of 9 answerable questions", wrote results/retrieval_words.csv, hit filled with
           yes/no on all nine answerable rows, q10 n/a; git commit "Word search and first
           retrieval run" -> 44bf6ca (search_words.py and the CSV); python -m
           askcode.check_freeze: "PASS  questions last changed in 0d1c827, before the first
           results commit 44bf6ca."
evidence:  HANDOUT Step 3; retrieval run over questions/questions.json at commit 0d1c827
           against the 230 chunks from split_corpus; results/retrieval_words.csv
risk:      q02 and q06 were misses (hit "no"), so the word baseline is already short of 9 of
           9; this is one deterministic run, and the CSV records only the top three chunks.

## Entry 5
artifact:  askcode/prompt.py at commit 19bf52a and askcode/answer.py at commit e5b2954
tool:      opencode v19.6.0 agentic editor, model DeepSeek V4.1 Flash (opencode-go) 2026-12-13
prompts:   the student's checkpoint 5 instruction, recorded verbatim in prompts/05-step4.md
review:    Read every line. parse_reply strips one optional ``` or ```json fence only when the
           first and last lines are fences, parses exactly one object, requires exactly the
           three keys, rejects bool line numbers and line 0, rejects a file with a null line
           and the reverse, and converts JSON errors to BadReply. build_prompt_five_part keeps
           SYSTEM literal so it never varies with question or chunks; I checked the example
           JSON is not one of my questions.
checks:    python -m pytest tests/test_answer.py -q: 15 passed in 0.02s; python -m pytest
           --ignore=tests/test_search_meaning.py -q: 41 passed in 0.13s; python -m
           askcode.run_eval --search words --context top3 --prompt five_part --dry-run:
           "Dry run: top3_words_five_part. Nothing is sent. Here is the prompt for q01:",
           all five labels present, code numbered from each chunk's start_line, question last;
           first three prompt lines "Goal:", "Answer questions about the requests library
           using only the code shown in the user message.", blank; last three prompt lines
           blank, "Question:", "When I call requests.get with only a URL, which function opens
           a Session, hands the request to it, and makes sure the session is closed
           afterwards?"; git commits "Five-part prompt with a stable system part." -> 19bf52a
           and "Strict reply check before trusting the model." -> e5b2954.
evidence:  HANDOUT Step 4; tests/test_prompt.py (7 passed) and tests/test_answer.py (15
           passed); dry-run prompt for q01
risk:      The checker validates only shape, not truth: a well-formed but wrong answer passes
           by design, which is what Step 5 measures; fence stripping accepts one fence layer
           only, per rule 1.

## Entry 6
artifact:  results/top3_words_five_part.csv at commit 0f13190 and results/whole_five_part.csv
           and results/gold_five_part.csv at commit 87ad383; valid JSON 10 of 10 in all three
           runs, right place 8 of 10 in top3 and 10 of 10 in whole and gold; my correct marks
           are 8 of 10 in top3 and 10 of 10 in whole and gold
tool:      askcode run_eval, openai opencode-go/deepseek-v4.1-flash, 2026-12-13: top3 22,735
           input / 2,617 output, $0.0050; whole 575,815 input / 3,539 output, $0.0885; gold
           7,651 input / 2,205 output, $0.0025
prompts:   the five-part prompt in askcode/prompt.py at commit 19bf52a; prompts/06-five-part-runs.md
review:    I read all ten replies and marked correct against questions.json: eight yes and two
           no. Both no rows had hit=no and the reply "not found in the code shown", so both
           are retrieval misses, not prompt failures. I marked q05 and q08 yes because each
           answers the cases its question asks with the right function and values; the
           unasked general branches are not required.
           No-row notes. q02: retrieval returned resolve_redirects, Response.__getstate__ and
           prepare_url, and the reply was "not found in the code shown", because
           CaseInsensitiveDict.__setitem__ is not in the top 3. q06: retrieval returned
           HTTPAdapter.send, add_headers and rebuild_auth, and the reply was "not found in
           the code shown", because HTTPAdapter.proxy_headers is not in the top 3.
           The whole-codebase run answered all ten; the gold run also answered all ten, so
           both top3 misses were retrieval, not generation. I marked q04 and q08 yes on all
           three runs because each answers the cases its question asks with the right function
           and values; the unasked general branches are not required.
checks:    python -m askcode.run_eval --search words --context top3 --prompt five_part: all
           ten asked, valid JSON 10 of 10, right place 8 of 10, tokens 22,735 in / 2,617 out,
           cost $0.0050, wrote results/top3_words_five_part.csv and ten ai_replies/*.json;
           correct column filled yes on q01, q03, q04, q05, q07, q08, q09, q10 and no on q02,
           q06, no blank cells, right_place left as run_eval computed it; git commit "Five-part
           top3 run, marked" -> 0f13190 (CSV plus ai_replies/).
           python -m askcode.run_eval --context whole --prompt five_part: all ten asked,
           valid JSON 10 of 10, right place 10 of 10, tokens 575,815 in / 3,539 out, cost
           $0.0885; --context gold --prompt five_part: all ten asked, valid JSON 10 of 10,
           right place 10 of 10, 7,651 in / 2,205 out, $0.0025; correct column filled yes on
           all ten rows of both CSVs with csv.DictWriter, 20 fields per row, no blank cells;
           git commit "Whole-codebase and gold runs, marked." -> 87ad383 (two CSVs plus the
           twenty new ai_replies/ files).
           python -m askcode.summary: top3 "10 of 10 | 8 of 10 | 8 of 10 | 22,735 | 2,617 |
           0.0050", whole "10 of 10 | 10 of 10 | 10 of 10 | 575,815 | 3,539 | 0.0885", gold
           "10 of 10 | 10 of 10 | 10 of 10 | 7,651 | 2,205 | 0.0025"
evidence:  HANDOUT Step 5; questions/questions.json at commit 0d1c827; the three marked CSVs
           and the saved replies in ai_replies/ (30 files)
risk:      One run per configuration, and reruns reuse saved replies; the whole dry-run
           estimate was low (543,251 estimated against 575,815 actual input tokens), so the
           cost came in at $0.0885 rather than $0.0815.
dataset:   questions/questions.json at commit 0d1c827; corpus requests v2.32.3
result:    top3 8 of 10 correct, 22,735 input / 2,617 output tokens, $0.0050; whole 10 of 10,
           575,815 / 3,539, $0.0885; gold 10 of 10, 7,651 / 2,205, $0.0025;
           results/top3_words_five_part.csv, results/whole_five_part.csv,
           results/gold_five_part.csv
changed:   Both top3 misses were retrieval failures, because hit was no and the gold run was
           correct, so I left the prompt alone and used them in Section 1 instead of editing
           the frozen questions.

## Entry 7
artifact:  results/top3_words_minimal.csv at commit 649f0d7
tool:      askcode run_eval, openai opencode-go/deepseek-v4.1-flash, 2026-12-13, 20,465 input
           and 15,098 output tokens, $0.0121
prompts:   the minimal prompt built by askcode/core.py build_prompt_minimal; prompts/07-minimal.md
review:    I marked every row against the same expected answers as the five-part run: only
           q01, q08 and q10 were valid JSON and correct. q02 and q06 ran to the 4096-token
           cap, without producing JSON output. q03, q04, q05, q07 and q09 wrote their lines
           as a string range, which our strict checker won't accept, though the content was
           right. Did not rerun with --fresh.
checks:    python -m askcode.run_eval --search words --context top3 --prompt minimal: all ten
           asked, valid JSON 3 of 10, right place 3 of 10, tokens 20,465 in / 15,098 out,
           cost $0.0121, wrote results/top3_words_minimal.csv and ten ai_replies/*.json;
           retrieved column verified identical row-for-row to results/top3_words_five_part.csv
           with csv.DictReader (same ids and order), so only the prompt differs; correct
           column filled with csv.DictWriter, yes on q01, q08, q10 and no on q02, q03, q04,
           q05, q06, q07, q09, 20 fields per row, no blank cells; git commit "Minimal prompt
           comparison, marked" -> 649f0d7 (CSV plus ai_replies/).
evidence:  HANDOUT Step 5; questions/questions.json at commit 0d1c827; results/top3_words_minimal.csv;
           askcode.summary Table 2 row "| top3_words_minimal | 3 of 10 | 3 of 10 | 3 of 10 |
           20,465 | 15,098 | 0.0121 |"
risk:      q02 and q06 each hit the 4,096-token completion cap, so those two failures are
           truncation as much as format; one run only, and a rerun would reuse saved replies.
dataset:   questions/questions.json at commit 0d1c827; corpus requests v2.32.3
result:    correct 3 of 10, 20,465 input / 15,098 output tokens, $0.0121;
           results/top3_words_minimal.csv
changed:   The five-part reply format is worth its extra tokens: with the minimal prompt, 7
           rows were lost for formatting reasons, 5 of those for line field issues, and 2
           because the model ran on and on with no limit.

## Entry 8
artifact:  askcode/search_meaning.py and results/retrieval_meaning.csv at commit 21f8b17,
           tagged a2-all-runs; meaning search found the right function in the top 3 for 7 of
           9 answerable questions
tool:      opencode v19.6.0 agentic editor, model DeepSeek V4.1 Flash (opencode-go) 2026-12-13
prompts:   the student's checkpoint 11 instruction, recorded verbatim in prompts/08-meaning.md
review:    Read every line. cosine returns 0.0 when either norm is zero and raises ValueError
           before arithmetic on a length mismatch; __init__ embeds name, newline and text for
           every chunk in one embed_passages call; search embeds only the question, sorts by
           score with input order breaking ties, and returns k even when nothing is relevant.
checks:    python -m pytest tests/test_search_meaning.py -q: 6 passed in 0.01s;
           python -m askcode.run_eval --search meaning --no-ai: exit code 0, "Right function
           in the top 3: 7 of 9 answerable questions", wrote results/retrieval_meaning.csv,
           hit filled yes/no on all nine answerable rows, q10 n/a; default passage batch
           rerun at 64 gave a byte-identical CSV and identical (id, hit, hit_rank) on all ten
           rows, then the default was restored to 16; git commit "Meaning search and its
           retrieval run" -> 21f8b17 (search_meaning.py and the CSV), tag a2-all-runs on that
           commit.
evidence:  HANDOUT Step 7; retrieval run over questions/questions.json at commit 0d1c827
           against the 230 chunks from split_corpus; results/retrieval_meaning.csv
risk:      I lowered the installed fastembed default passage batch size from 256 to 16 to
           ensure that the 230 chunks fit in this machine's available memory. Batch size
           doesn't affect the vectors, and I confirmed that hit and hit_rank were the same at
           batch 64.

## Entry 9
artifact:  results/retrieval_words.csv at commit 44bf6ca and results/retrieval_meaning.csv at
           commit 21f8b17; both searches found the right function in the top 3 for 7 of 9
           answerable questions, from different misses
tool:      askcode run_eval (search meaning) and fastembed BAAI/bge-small-en-v1.5,
           2026-12-13
prompts:   the student's checkpoint 11 instruction, recorded verbatim in prompts/09-meaning-run.md
review:    Compared hit and hit_rank with retrieval_words row by row. Meaning search won q06,
           which word search missed totally, as the question is about proxy credentials but
           the function is called proxy_headers; word search won q01, which meaning search
           missed as the question says requests.get and meaning search prefers the api.request
           wording in close proximity. Both searches found 7 of 9.
checks:    csv.DictReader comparison of (id, hit, hit_rank) over the two CSVs: q03, q04, q07,
           q08 and q09 hit rank 1 in both; q05 hit rank 1 in words and rank 3 in meaning; q01
           words yes rank 1, meaning no; q02 no in both; q06 words no, meaning yes rank 1; q10
           n/a in both; word hits 7, meaning hits 7.
evidence:  HANDOUT Step 7; questions/questions.json at commit 0d1c827; both retrieval CSVs
           over the same 230 chunks; python -m askcode.summary Table 4
dataset:   questions/questions.json at commit 0d1c827; corpus requests v2.32.3; 230 chunks
result:    word search 7 of 9, meaning search 7 of 9; results/retrieval_words.csv and
           results/retrieval_meaning.csv
changed:   The two searches miss different questions, and the meaning misses are wording
           mismatches rather than absence of the concept: q06 is found by meaning search even
           though the expected name shares no word with the question, while q01 is found by
           word search because the question names requests.get. Neither search alone reaches
           9 of 9, so a decision rule should use the union or pick per question.

## Entry 10
artifact:  REPORT.md and this ledger at the a2-submit commit, filled from
           python -m askcode.summary and the committed result CSVs.
tool:      opencode v19.6.0 agentic editor, model DeepSeek V4.1 Flash (opencode-go) 2026-12-13
prompts:   the student's final read-through instruction, recorded verbatim in
           prompts/10-report.md
review:    Read every number in the report against the committed results: Tables 1 and 2 were
           pasted byte-identical from python -m askcode.summary; the section 1 rows come from
           Table 3 and the CSVs (q02 and q06 hit no, correct with gold yes, fault retrieval);
           the section 2 ratios were recomputed (575,815 / 22,735 = 25.3 and $0.0885 /
           $0.0050 = 17.7); sections 3 to 5 were checked against the minimal and retrieval
           CSVs and Table 4.
checks:    python -m askcode.summary: four tables, as pasted in REPORT.md; scripted row
           comparison of the report's Table 1 and Table 2 cells against the summary output:
           identical; q03 replies in ai_replies/: "282-300" as a string for the minimal prompt
           and 295 as an integer for the five-part prompt; 575,815 / 22,735 = 25.33 and
           0.0885 / 0.0050 = 17.7.
evidence:  HANDOUT Step 8; python -m askcode.summary; results/retrieval_words.csv,
           results/retrieval_meaning.csv, results/top3_words_five_part.csv,
           results/top3_words_minimal.csv, results/whole_five_part.csv; ai_replies/
risk:      Each row is one run, and reruns reuse saved replies, so the marked correct columns
           would not change without new answers; the 20-question crossover in section 5 is an
           extrapolation from per-question token cost, not a measured run.
