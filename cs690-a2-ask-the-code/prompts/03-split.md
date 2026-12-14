# 03 — Checkpoint 3: write the splitter, test it, commit it

Student instruction, 2026-12-13, verbatim:

> Checkpoint 3: I accept that reading of the chunking rules, module body and class body only,
> methods as ClassName.method, decorator line as start_line, source.split("\n"), forward-slash
> relative paths, file order, split_corpus sorted by relative path string. Write split_file and
> split_corpus, then run pytest tests/test_split.py. That should print "8 passed", report 230
> chunks and show should_strip_auth at sessions.py 127 to 157.
>
> Run pytest tests/test_questions.py and commit askcode/split.py with message Split the corpus
> into function chunks. Write Entry 3 in LEDGER.md and prompts/03-split.md; my review text is,
> quote it: "Read every line. The traversal is tree.body plus class bodies only, so the seven
> defs nested in functions and the three under module-level if/try blocks are excluded; that
> is where 230 comes from. Decorator start is the minimum decorator line, text is split on
> newline, paths use as_posix, and split_corpus sorts by relative path." Put the commands and
> results in checks, including the SHA and both pytest summaries.

Commands run:

```bash
source .venv/bin/activate
python -m pytest tests/test_split.py -q
python -m pytest tests/test_questions.py -q
git add askcode/split.py && git commit -m "Split the corpus into function chunks"
```

Results: `8 passed in 0.08s`; `split_corpus(CORPUS_DIR)` = 230 chunks,
`SessionRedirectMixin.should_strip_auth` at `sessions.py` 127–157; `4 passed in 0.04s`;
commit `5ccfca4` (split.py only).
