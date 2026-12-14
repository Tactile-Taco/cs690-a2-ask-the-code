# Assignment 2 Report: Ask the Code

Name: Luke Hill
Provider and model: openai, opencode-go/deepseek-v4.1-flash
Prices used (per million tokens, input and output), and the page you found them on:
  input $0.15  output $0.60  — https://opencode.ai/docs/zen

## Table 1. Finding the right function

| Run | Right function in top 3 |
| --- | --- |
| retrieval_words | 7 of 9 |
| retrieval_meaning | 7 of 9 |

## Table 2. Answers

| Run | Valid JSON | Right place | Correct (your marks) | Input tokens | Output tokens | Cost (USD) |
| --- | --- | --- | --- | --- | --- | --- |
| top3_words_five_part | 10 of 10 | 8 of 10 | 8 of 10 | 22,735 | 2,617 | 0.0050 |
| whole_five_part | 10 of 10 | 10 of 10 | 10 of 10 | 575,815 | 3,539 | 0.0885 |
| gold_five_part | 10 of 10 | 10 of 10 | 10 of 10 | 7,651 | 2,205 | 0.0025 |
| top3_words_minimal | 3 of 10 | 3 of 10 | 3 of 10 | 20,465 | 15,098 | 0.0121 |

## 1. Whose fault is it? (Step 5)

One row for every question marked `no` in top3_words_five_part. Take the first three
columns from Table 3 of `python -m askcode.summary`. Fault is retrieval, generation or
both, following the rule in Step 5. Evidence is one sentence about what you saw in the
reply or the retrieved functions.

| Question | Hit in top 3 | Correct with gold context | Fault | Evidence |
| --- | --- | --- | --- | --- |
| q02 | no | yes | retrieval | Retrieval found resolve_redirects, Response.__getstate__ and prepare_url, but not CaseInsensitiveDict.__setitem__; the reply was "not found in the code shown". |
| q06 | no | yes | retrieval | Retrieval found HTTPAdapter.send, add_headers and rebuild_auth, but not HTTPAdapter.proxy_headers; the reply was "not found in the code shown". |

## 2. Paste everything or search? (Step 5)

Compare top3_words_five_part with whole_five_part: correct answers, input tokens and cost
for each, from Table 2. In two or three sentences: did pasting the whole codebase give
better answers, and was the difference worth the price?

Searching sent 8 correct of 10 for 22,735 input tokens at $0.0050. Pasting the whole
codebase sent 10 correct for 575,815 tokens at $0.0885, so it gained two answers at 25.3
times the input tokens and 17.7 times the cost. For a handful of one-off questions, this
accuracy is worth around $0.09; for a large question set, it is not.

## 3. Minimal prompt against five-part prompt (Step 6)

Which prompt did better on right place, and which on correct? Give both numbers for both
prompts. Name one question where the two prompts' replies differed, and say what
differed.

The five-part prompt got right place 8 of 10 and correct 8 of 10, while the minimal prompt
got right place 3 of 10 and correct 3 of 10. On q03 the replies differed: the minimal
prompt returned "282-300" as the string value and was therefore not marked as valid JSON,
while the five-part prompt returned the integer 295. This difference arises from the
reply-format rule requesting an integer line, which only the five-part prompt states.

## 4. Word search against meaning search (Step 7)

Name one question meaning search ranked higher than word search, and one question word
search ranked higher than meaning search, with the ranks from Table 4 of
`python -m askcode.summary`. If no such question exists, say so. In one sentence each,
say why you think each search won.

Meaning search ranked q06 higher: not in the top 3 with words against rank 1 with meaning,
because the question describes proxy credentials while the function is named proxy_headers,
which word search does not connect. Word search ranked q01 higher: rank 1 with words
against not in the top 3 with meaning, because the question says requests.get and word
search matches that token in the api.request chunk.

## 5. Your decision rule (Step 8)

One rule for this codebase: when would you paste everything, and when would you search?
Cite the measured cost and the measured correct count of both designs.

For a small set of questions, paste wins on answer quality. It got all 10 right
($0.0885) while search got 8 of 10 ($0.0050). Once I have more than 20 or so questions to
answer in a session, search is worth using because the whole-codebase approach becomes more
expensive the more questions there are. At this size, it gets 8 of 10 but is still about
18 times cheaper than pasting.
