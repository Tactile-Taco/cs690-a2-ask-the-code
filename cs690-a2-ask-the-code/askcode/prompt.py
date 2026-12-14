"""Step 4, part A: the five-part prompt from the Week 3 slides.

YOUR CODE. Read HANDOUT.md, Step 4, first.
Check your work with:  pytest tests/test_prompt.py
"""

from __future__ import annotations

from askcode.core import NO_CODE, Chunk, Prompt, format_chunk  # noqa: F401

SYSTEM = """Goal:
Answer questions about the requests library using only the code shown in the user message.

Inputs and outputs:
The user message contains code chunks with their file, function name and line numbers, then one question. You reply with one JSON object.

Rules:
- Answer only from the code shown. Do not use outside knowledge.
- If the code shown does not answer the question, reply with the answer "not found in the code shown", with null for both file and line.
- Name the function that owns the behaviour, and cite the file exactly as written in the chunk header and a line inside that function.
- Output JSON only, with nothing before or after it.

Example:
Question: Which function builds the default request headers?
{"answer": "default_headers builds a CaseInsensitiveDict with the User-Agent, Accept-Encoding, Accept and Connection headers.", "file": "utils.py", "line": 900}

Reply format:
Reply with exactly one JSON object with keys "answer" (a string), "file" (a string or null) and "line" (an integer or null). Output nothing before or after the JSON object."""


def build_prompt_five_part(question: str, chunks: list[Chunk]) -> Prompt:
    """Build the prompt your pipeline sends to the AI.

    Requirements. The tests check each one.

    1. prompt.system holds the five parts from slide 6. Each part starts on its own
       line with its label, in this order:
           Goal:
           Inputs and outputs:
           Rules:
           Example:
           Reply format:
    2. Rules tell the model to answer only from the code shown, and, when that code
       does not answer the question, to reply with the answer
       "not found in the code shown" and null for both file and line.
    3. Example holds one sample question and its correct reply written as a JSON
       object with the keys "answer", "file" and "line". Do not use one of your own
       ten questions.
    4. Reply format asks for exactly one JSON object with the keys "answer" (a string),
       "file" (a string or null) and "line" (an integer or null), with nothing before
       or after it.
    5. prompt.system is the same text for every question and every set of chunks.
       It is the stable part of the prompt, so it goes first (slide 26).
    6. prompt.user is a line "Code:", then every chunk shown with format_chunk(chunk)
       in the order given, separated by blank lines, then a line "Question:", then
       the question. The question comes last. If chunks is empty, put NO_CODE under
       "Code:" instead.
    """
    parts = [format_chunk(chunk) for chunk in chunks] or [NO_CODE]
    user = "Code:\n" + "\n\n".join(parts) + "\n\nQuestion:\n" + question
    return Prompt(system=SYSTEM, user=user)
