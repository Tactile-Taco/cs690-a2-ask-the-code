# 07 — Minimal prompt comparison

Student instruction, 2026-12-13, verbatim:

> Approved. That's ~20,380 input tokens at a total of $0.0031 ($0.15/M). Add ~2,000 output
> tokens at $0.60/M and you're still under a cent.
>
> Run a minimal prompt on the same top3 words retrieval; remove --fresh. Before you mark,
> verify that the retrieved column is the same as in top3_words_five_part.csv row-for-row,
> so the only difference is the prompt. Report per-question lines, run summary, and whether
> retrieved is the same.
>
> Verdicts for the minimal run:
>
> q01 yes
> q02 no
> q03 no, ran to 4096 tokens no JSON
> q04 no, line range written as string
> q05 no, line range as string
> q06 no, ran to 4096 tokens and failed to return JSON
> q07 no
> q08 yes
> q09 no, line range written as string "409-481 (specific checks on the function itself)"
> q10 yes
>
> Fill the correct column with these values using the csv module, leave right_place as-is and
> verify that 20 fields per row and no blank mark.
>
> Commit results/top3_words_minimal.csv and ai_replies with the message "Minimal prompt
> comparison, marked". Then run python -m askcode.summary and paste Table 2 here in its
> entirety.
>
> And then write entry 7 with the SHA, dataset, result and changed. For my review: "I marked
> every row of the minimal prompt with the same criteria as I used for the five part version.
> The same expected answers were used, and only q01, q08, and q10 gave valid results; the
> others didn't even output valid JSON, or outputted their line number as a range like
> '282-300', which the checker considers invalid." And for the changed: "The five-part answer
> format rule has paid for itself, even when there's a cost. Only three of the ten rows were
> correct for the minimal prompt. Seven of the ten lost to formatting errors, five of which
> were because of the line range problem." Please create prompts/07-minimal.md.

Commands run:

```bash
source .venv/bin/activate
python -m askcode.run_eval --search words --context top3 --prompt minimal
python -m askcode.summary
git add results/top3_words_minimal.csv ai_replies
git commit -m "Minimal prompt comparison, marked"
```

Run output, per question:

```
  [1/10] q01: asked, 1311 in, 289 out
  [2/10] q02: asked, 2234 in, 4096 out
  [3/10] q03: asked, 1075 in, 332 out
  [4/10] q04: asked, 2230 in, 717 out
  [5/10] q05: asked, 1480 in, 571 out
  [6/10] q06: asked, 1628 in, 4096 out
  [7/10] q07: asked, 2188 in, 1072 out
  [8/10] q08: asked, 3052 in, 393 out
  [9/10] q09: asked, 2667 in, 869 out
  [10/10] q10: asked, 2600 in, 2663 out
```

Run summary:

```
Run: top3_words_minimal
Valid JSON:  3 of 10
Right place: 3 of 10
Tokens: 20,465 in, 15,098 out
Cost: $0.0121
```

Retrieved column: identical row-for-row to `top3_words_five_part.csv` (10 rows, same ids and
order, no differences), so only the prompt differs.

Marked correct: yes on q01, q08, q10; no on q02, q03, q04, q05, q06, q07, q09.

Commit `649f0d7` — `Minimal prompt comparison, marked`.
