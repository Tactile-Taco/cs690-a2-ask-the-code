# 09 — Checkpoint 7: batch-size invariance check, commit, tag

Student instruction, 2026-12-13, verbatim:

> Before committing: check the small batch didn't change the ranking. Copy
> results/retrieval_meaning.csv to /tmp/meaning16.csv. Set fastembed's default batch to 64.
> Rerun the meaning eval. Diff just the id, hit, and hit_rank columns against
> /tmp/meaning16.csv. Set it back to 16. Tell me whether those three columns are the same.
>
> If so, please commit askcode/search_meaning.py and results/retrieval_meaning.csv with the
> message "Meaning search and its retrieval run". Tag a2-all-runs.
>
> Entry 8: review and quote: "Read every line. cosine returns 0.0 when either norm is zero
> and raises ValueError before arithmetic on a length mismatch; __init__ embeds name,
> newline and text for every chunk in one embed_passages call; search embeds only the
> question, sorts by score with input order breaking ties, and returns k even when nothing
> is relevant." Add to Entry 8 risk: "I lowered the installed fastembed default passage batch
> size from 256 to 16 to ensure that the 230 chunks fit in this machine's available memory.
> Batch size doesn't affect the vectors, and I confirmed that hit and hit_rank were the same
> at batch 64."
>
> Entry 9: review and quote: "Compared hit and hit_rank with retrieval_words row by row.
> Meaning search won q06, which word search missed totally, as the question is about proxy
> credentials but the function is called proxy_headers; word search won q01, which meaning
> search missed as the question says requests.get and meaning search prefers the api.request
> wording in close proximity. Both searches found 7 of 9."
>
> Write the prompt files prompts/08-meaning.md and prompts/09-meaning-run.md. Report the SHA
> and the a2-all-runs tag.

Commands run:

```bash
cp results/retrieval_meaning.csv /tmp/meaning16.csv
# text_embedding_base.py: passage_embed batch_size default 16 -> 64
.venv/bin/python -m askcode.run_eval --search meaning --no-ai 2>&1 | tee /tmp/meaning64-run.log | tail -20
python  # csv.DictReader diff of (id, hit, hit_rank) against /tmp/meaning16.csv
# text_embedding_base.py: passage_embed batch_size default 64 -> 16
.venv/bin/python -m pytest tests/test_search_meaning.py -q
git commit -m "Meaning search and its retrieval run"   # search_meaning.py and the CSV only
git tag a2-all-runs
```

Results:

```
Run: retrieval_meaning
Right function in the top 3: 7 of 9 answerable questions
Wrote results/retrieval_meaning.csv
[took 24.23s]
```

Diff of `(id, hit, hit_rank)`, 10 rows: all SAME; also `cmp` reports the whole CSV byte-identical
between batch 16 and batch 64. `pytest tests/test_search_meaning.py`: 6 passed in 0.01s.

Commit `21f8b17` — `Meaning search and its retrieval run` (`askcode/search_meaning.py`,
`results/retrieval_meaning.csv`). Tag `a2-all-runs` -> `21f8b17`.
