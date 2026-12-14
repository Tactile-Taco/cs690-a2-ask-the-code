# 01 — Gate 1: provider, model, prices, setup check

Student instruction, 2026-12-13, verbatim:

> Gate 1. My review. Provider is OpenAI Compatible, through the Bifrost endpoint. Model is
> Deepseek V4.1 Flash. AI_MODEL = opencode-go/deepseek-v4.1-flash
>
> Input is 0.15/output 0.60 per million tokens as per model page on opencode.ai/docs/zen.
>
> Leave the .env alone. Run python -m askcode.check_setup with the venv activated. One tiny
> paid call approved, less than a cent. Paste the output here. Don't touch anything else.
>
> Then prompts/01-setup.md with the instructions I gave and Entry 1 of the ledger. "I opened
> opencode's model page and recorded input and output prices for the model I opened and
> selected. I kept .env as it was, and gitignored before putting the api key in. I checked
> setup output, line by line." Evidence is HANDOUT: Step 0 and README Setup 4-5. Risk: "The
> page shows a promotional price and list price side by side. I only took a note of what I was
> told to use."

Command run:

```bash
source .venv/bin/activate && python -m askcode.check_setup
```

Output: all checks passed; AI call replied `ok` (37 tokens in, 13 out); embedding model
BAAI/bge-small-en-v1.5 loaded.
