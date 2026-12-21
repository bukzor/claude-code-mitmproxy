"""The `content` of a traffic-log record: the body, decoded per its headers.

`CLAUDE.kb/traffic-log-body-format.md` is the format's contract with readers.

The decoders are not `mitmproxy.net.encoding`'s: those return the readable part
of a truncated gzip or zstd stream as if it were the whole body, and take any
name they don't know for a Python codec. brotli and zstandard are mitmproxy's
own dependencies, imported at first use so this module needs neither to import.
"""

from __future__ import annotations

import base64
import gzip
import json
import zlib
from collections.abc import Iterable
from typing import Any


class Undecodable(Exception):
    """The body is not what its Content-Encoding says, or that is unsupported."""


def _gunzip(raw: bytes) -> bytes:
    try:
        return gzip.decompress(raw)
    except (gzip.BadGzipFile, EOFError, zlib.error) as exc:
        raise Undecodable from exc


def _inflate(raw: bytes) -> bytes:
    try:
        return zlib.decompress(raw)
    except zlib.error as exc:
        raise Undecodable from exc


def _unbrotli(raw: bytes) -> bytes:
    import brotli

    try:
        return brotli.decompress(raw)
    except brotli.error as exc:
        raise Undecodable from exc


def _unzstd(raw: bytes) -> bytes:
    import zstandard

    stream = zstandard.ZstdDecompressor().decompressobj()
    try:
        decoded = stream.decompress(raw)
    except zstandard.ZstdError as exc:
        raise Undecodable from exc
    if not stream.eof or stream.unused_data:
        raise Undecodable("not exactly one whole zstd frame")
    return decoded


# Everything Claude Code offers in Accept-Encoding.
DECODERS = {"gzip": _gunzip, "deflate": _inflate, "br": _unbrotli, "zstd": _unzstd}


def _decode(content: bytes, headers: Iterable[tuple[bytes, bytes]]) -> bytes:
    """Undo every Content-Encoding, last applied first."""
    if not content:
        return content  # a HEAD or 304 names an encoding and carries no body
    encodings = b",".join(v for k, v in headers if k.lower() == b"content-encoding")
    for name in reversed(encodings.decode("latin-1").lower().split(",")):
        if not name.strip():
            continue  # no header, or an empty list element
        elif name.strip() in DECODERS:
            content = DECODERS[name.strip()](content)
        else:
            raise Undecodable(name)
    return content


def json_or_text(raw: bytes) -> object:
    """`raw` parsed if it is JSON, else as utf-8; UnicodeDecodeError if neither."""
    try:
        return json.loads(raw)
    except ValueError:  # JSONDecodeError, or UnicodeDecodeError from its sniffing
        return raw.decode("utf-8")


def render(message: dict[str, Any]) -> dict[str, Any]:
    """A mitmproxy message state with its body made readable, or else base64 of
    the wire bytes with `content_encoding` beside it to say so."""
    content = message["content"]
    if content is None:
        return message
    try:
        body = json_or_text(_decode(content, message["headers"]))
    except (Undecodable, UnicodeDecodeError):
        return {
            **message,
            "content": base64.b64encode(content).decode("ascii"),
            "content_encoding": "base64",
        }
    else:
        return {**message, "content": body}
