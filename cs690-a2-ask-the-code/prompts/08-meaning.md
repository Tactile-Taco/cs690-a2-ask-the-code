# 08 — Checkpoint 7 (meaning half): meaning search and its retrieval run

Student instruction, 2026-12-13, verbatim:

> The meaning run is OOM-killed - fastembed is trying to embed all 230 chunks in a single
> batch of 256 @ 512 tokens. Edit the base fastembed class to use a smaller default batch
> size instead.
>
> - In `.venv/lib/python3.12/site-packages/fastembed/text/text_embedding_base.py`
> - Find `def passage_embed(self, texts: Iterable[str], **kwargs: Any)`. Change this to
>   `    def passage_embed(self, texts: Iterable[str], batch_size: int = 16, **kwargs: Any)`
> - Then replace `yield from self.embed(texts, **kwargs)` with
>   `         yield from self.embed(texts, batch_size=batch_size, **kwargs)`
>
> - Re-run `.venv/bin/python -m askcode.run_eval --search meaning --no-ai 2>&1 | tee
>   /tmp/meaning-run.log | tail -20`
> - Report the exit code, the "Right function in the top 3" line, and the table of
>   ids/hit/hit_rank

Commands run:

```bash
# .venv/.../fastembed/text/text_embedding_base.py
#   def passage_embed(self, texts, batch_size: int = 16, **kwargs)
#   yield from self.embed(texts, batch_size=batch_size, **kwargs)
.venv/bin/python -m askcode.run_eval --search meaning --no-ai 2>&1 | tee /tmp/meaning-run.log | tail -20
```

Result: exit code 0, 22.58s, no OOM.

```
Run: retrieval_meaning
Right function in the top 3: 7 of 9 answerable questions
Wrote results/retrieval_meaning.csv
```

The `yield from` line was indented 8 spaces, not the 9 in the instruction: 9 spaces is a
hard `IndentationError` and would make the base class unimportable. `TextEmbedding`
(used by `askcode/embed.py` via its `self.model`) does not override `passage_embed`, so the
base method now forwards `batch_size=16` to `OnnxTextEmbedding.embed`.

| id | hit | hit_rank |
| --- | --- | --- |
| q01 | no | |
| q02 | no | |
| q03 | yes | 1 |
| q04 | yes | 1 |
| q05 | yes | 3 |
| q06 | yes | 1 |
| q07 | yes | 1 |
| q08 | yes | 1 |
| q09 | yes | 1 |
| q10 | n/a | |
