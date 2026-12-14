"""Step 4, part B: check the AI's reply before your program trusts it.

YOUR CODE. Read HANDOUT.md, Step 4, first.
Check your work with:  pytest tests/test_answer.py
"""

from __future__ import annotations

import json  # noqa: F401  (you will need it)

from askcode.core import BadReply  # noqa: F401  (raise this for every bad reply)


def parse_reply(text: str) -> dict:
    """Check the model's reply and return {"answer": ..., "file": ..., "line": ...}.

    Accept the reply only if every rule holds. Otherwise raise BadReply with a short
    message that says which rule failed. Never let a different exception escape.

    1. After stripping whitespace, the reply is one JSON object. The only thing
       allowed around it is a single Markdown code fence: a first line of ``` or
       ```json, and a last line of ```. Any other text before or after the object
       makes the reply bad.
    2. The object has exactly the keys "answer", "file" and "line": none missing,
       none extra.
    3. "answer" is a string that is not empty or only whitespace.
    4. "file" is a non-empty string or null. "line" is an integer or null; true and
       false do not count as integers, and an integer line must be at least 1.
    5. "file" and "line" are both null, or both set.

    Return a new dict with exactly the three keys and the values from the reply.
    """
    text = text.strip()
    lines = text.split("\n")
    if (
        len(lines) >= 3
        and lines[0] in ("```", "```json")
        and lines[-1] == "```"
    ):
        text = "\n".join(lines[1:-1]).strip()

    try:
        obj = json.loads(text)
    except json.JSONDecodeError as exc:
        raise BadReply(f"reply is not one JSON value: {exc}") from exc
    if not isinstance(obj, dict):
        raise BadReply("reply is not a JSON object")

    if set(obj) != {"answer", "file", "line"}:
        raise BadReply("reply must have exactly the keys answer, file and line")

    answer = obj["answer"]
    file = obj["file"]
    line = obj["line"]

    if not isinstance(answer, str) or not answer.strip():
        raise BadReply("answer must be a non-empty string")

    if file is not None and (not isinstance(file, str) or file == ""):
        raise BadReply("file must be a non-empty string or null")

    if line is not None and (
        not isinstance(line, int) or isinstance(line, bool) or line < 1
    ):
        raise BadReply("line must be an integer of at least 1, or null")

    if (file is None) != (line is None):
        raise BadReply("file and line must both be null or both be set")

    return {"answer": answer, "file": file, "line": line}
