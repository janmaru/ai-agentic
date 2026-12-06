"""Tokens of a prompt, for the live window of the slide "Il prompt: claude -p".

Claude's tokenizer is not public, so the pieces and their IDs come from an open BPE tokenizer
(tiktoken, o200k_base) as an example. No Anthropic API call: the demos use `claude -p` only.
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
