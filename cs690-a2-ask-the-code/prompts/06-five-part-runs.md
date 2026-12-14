# 06 — Step 5: the five-part runs

Student instruction, 2026-12-13, verbatim:

> Approved. Checkpoint 6 costs about $0.0034 (22,973 input tokens at $0.15/M), plus a few
> cents for output at $0.60/M, so this session stays well under my $1 cap.
>
> Run the top3 five-part run, with no `--fresh`, so I can rerun it for free with saved
> replies. Report per-question what the command outputs (asked, or saved, and tokens in/out),
> and list the files written out under `results/` and `ai_replies/`. I'll handle filling out
> the correct column.
>
> Verdicts: q01: yes q02: no q03: yes q04: yes q05 yes q06 no q07 yes, q08 yes q09 yes q10 yes.
> No rows: one-line notes for Section 1. q02 retrieval returned resolve_redirects,
> Response.__getstate__, prepare_url, reply "not found in the code shown", because
> CaseInsensitiveDict.__setitem__ isn't in the top 3. q06 retrieval returned HTTPAdapter.send,
> add_headers, rebuild_auth; reply "not found in the code shown", HTTPAdapter.proxy_headers
> not in top 3. Fill only the correct column in results/top3_words_five_part.csv with these
> values, don't fill in the right_place column, make sure you don't leave the correct cells
> blank, commit results/top3_words_five_part.csv with ai_replies folder, message: "Five-part
> top3 run, marked". Run python -m askcode.summary; paste the Table 2 row for
> top3_words_five_part, which should not have the (unmarked) suffix. Open Entry 6 in
> LEDGER.md for the three Step 5 runs. Fill with these top3 numbers (8 of 10 correct, 22,735
> input, 2,617 output, $0.0050); hold off adding the whole and gold numbers until you finish
> those runs. My review so far: "I read all ten replies and marked correct against
> questions.json: eight yes and two no. Both no rows had hit=no and the reply 'not found in
> the code shown', so both are retrieval misses, not prompt failures. I marked q05 and q08
> yes because each answers the cases its question asks with the right function and values;
> the unasked general branches are not required." Also add the no-row marking notes to the
> entry, and make prompts/06-five-part-runs.md.

Commands run:

```bash
source .venv/bin/activate
python -m askcode.run_eval --search words --context top3 --prompt five_part
python -m askcode.summary
git add results/top3_words_five_part.csv ai_replies
git commit -m "Five-part top3 run, marked"
```

Run output, per question:

```
  [1/10] q01: asked, 1538 in, 236 out
  [2/10] q02: asked, 2461 in, 175 out
  [3/10] q03: asked, 1302 in, 174 out
  [4/10] q04: asked, 2457 in, 502 out
  [5/10] q05: asked, 1707 in, 185 out
  [6/10] q06: asked, 1855 in, 121 out
  [7/10] q07: asked, 2415 in, 637 out
  [8/10] q08: asked, 3279 in, 230 out
  [9/10] q09: asked, 2894 in, 307 out
  [10/10] q10: asked, 2827 in, 50 out
```

Summary:

```
Run: top3_words_five_part
Valid JSON:  10 of 10
Right place: 8 of 10
Tokens: 22,735 in, 2,617 out
Cost: $0.0050
```

Marked correct: yes on q01, q03, q04, q05, q07, q08, q09, q10; no on q02, q06.
Table 2 row: `| top3_words_five_part | 10 of 10 | 8 of 10 | 8 of 10 | 22,735 | 2,617 | 0.0050 |`

Commit `0f13190` — `Five-part top3 run, marked`.
