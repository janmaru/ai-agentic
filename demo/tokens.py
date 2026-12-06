"""Tokens of a prompt, for the live window of the slide "Il prompt: claude -p".

Claude's tokenizer is not public, so the pieces and their IDs come from an open BPE tokenizer
(tiktoken, o200k_base) as an example; the exact count for Claude comes from the
`count_tokens` endpoint, which returns only the number, not the pieces.
"""

import os
from functools import cache
from pathlib import Path

# The encoding file is downloaded once and kept in the repo (not in git): the slide works offline.
os.environ.setdefault("TIKTOKEN_CACHE_DIR", str(Path(__file__).resolve().parent.parent / ".cache" / "tiktoken"))

import tiktoken  # noqa: E402

ENCODING = "o200k_base"
MAX_TEXT = 2000


@cache
def _encoding():
    return tiktoken.get_encoding(ENCODING)


def _piece(raw: bytes) -> str:
    # A token can hold only part of a character's bytes (emoji, accents): those show as \xNN.
    return raw.decode("utf-8", errors="backslashreplace")


def example_tokens(text: str) -> list[dict]:
    """Pieces and IDs of the example tokenizer, in order (bytes that are not a whole character as \\xNN)."""
    enc = _encoding()
    return [{"text": _piece(enc.decode_single_token_bytes(i)), "id": i} for i in enc.encode(text[:MAX_TEXT])]


@cache
def _overhead() -> int:
    # count_tokens counts the whole user message: the tokens around the text are measured once,
    # on a one-character text, and subtracted.
    return _count_message("x") - 1


def _count_message(text: str) -> int:
    from common import MODEL, get_client  # imported here: the example tokenizer needs no credentials

    res = get_client().messages.count_tokens(model=MODEL, messages=[{"role": "user", "content": text}])
    return res.input_tokens


def claude_count(text: str) -> int | None:
    """Exact number of Claude tokens of the text, or None if the API cannot be reached."""
    try:
        return max(1, _count_message(text[:MAX_TEXT]) - _overhead())
    except (Exception, SystemExit):  # no credentials or no network: the slide shows only the example
        return None
