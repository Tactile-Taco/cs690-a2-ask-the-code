# 04 — Checkpoint 4 (search half): word search and first retrieval run

Student instruction, 2026-12-13, verbatim:

> Checkpoint 4 (search half) approved: tokenisation matches the docstring. Now:
>
> 1. pytest tests/test_search_words.py must be 7 passed.
> 2. `python -m askcode.run_eval --search words --no-ai` must print "Right function in the top
>    3: N of 9 answerable questions" and write results/retrieval_words.csv. The hit must be
>    filled on all 9 rows; the exception is q10 which is n/a. Report N and the CSV rows (id,
>    hit, hit_rank) here.
> 3. `git add askcode/search_words.py results/retrieval_words.csv && git commit -m "Word search
>    and first retrieval run"`
> 4. `python -m askcode.check_freeze` must print PASS with the questions commit before the
>    results commit.
>
> No changes are being requested to questions/questions.json.
>
> Write your Entry 4 of LEDGER.md, and prompts/04-search-words.md with exactly this review:
> "Read every line and checked each rule against the docstring: question word set minus
> STOPWORDS, chunk word set from name plus text, df over those sets, log(N/df), round to 6
> places, keep only scores above zero, stable sort so ties stay in input order, and empty
> question or empty chunk list gives an empty list. No changes were needed." Put the 3 command
> results from above into the checks section and the hit count into the "artifact/evidence"
> section. Report the SHA of that last commit, N, and the check_freeze line.

Commands run:

```bash
source .venv/bin/activate
python -m pytest tests/test_search_words.py -q
python -m askcode.run_eval --search words --no-ai
git add askcode/search_words.py results/retrieval_words.csv
git commit -m "Word search and first retrieval run"
python -m askcode.check_freeze
```

Results:

```
7 passed in 0.04s
Right function in the top 3: 7 of 9 answerable questions
Wrote results/retrieval_words.csv
PASS  questions last changed in 0d1c827, before the first results commit 44bf6ca.
```

Commit `44bf6ca` — `Word search and first retrieval run`.

| id | hit | hit_rank |
| --- | --- | --- |
| q01 | yes | 1 |
| q02 | no | |
| q03 | yes | 1 |
| q04 | yes | 1 |
| q05 | yes | 1 |
| q06 | no | |
| q07 | yes | 1 |
| q08 | yes | 1 |
| q09 | yes | 1 |
| q10 | n/a | |
