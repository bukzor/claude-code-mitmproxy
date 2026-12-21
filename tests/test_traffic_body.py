"""traffic_body decodes a body by its Content-Encoding header, or says it didn't.

The failure that matters is a silent one: a body cut short or left compressed
that reads as if it were the whole answer (CLAUDE.kb/traffic-log-body-format.md).
"""

from __future__ import annotations

import base64
import gzip
import json
import subprocess
import sys
import zlib

import brotli
import pytest
import zstandard

from claude_mitmproxy import repo_paths
from claude_mitmproxy import traffic_body

BODY = {"type": "message", "text": "naïve " * 50}
PLAIN = json.dumps(BODY).encode()


def zstd_stream(raw: bytes) -> bytes:
    """As a server streams it: no content size in the frame header."""
    compressor = zstandard.ZstdCompressor().compressobj()
    return compressor.compress(raw) + compressor.flush()


ENCODE = {
    "gzip": gzip.compress,
    "br": brotli.compress,
    "deflate": zlib.compress,
    "zstd": zstd_stream,
}


def render(content: bytes | None, *encodings: str) -> dict:
    headers = (
        (b"Content-Type", b"application/json"),
        *((b"Content-Encoding", e.encode()) for e in encodings),
    )
    rendered = traffic_body.render({"headers": headers, "content": content})
    assert rendered.pop("headers") == headers  # stored as received
    return rendered


def as_base64(wire: bytes) -> dict:
    return {
        "content": base64.b64encode(wire).decode("ascii"),
        "content_encoding": "base64",
    }


@pytest.mark.parametrize("encoding", ENCODE)
def test_decodes_what_the_header_names(encoding):
    assert render(ENCODE[encoding](PLAIN), encoding) == {"content": BODY}


@pytest.mark.parametrize("encoding", ENCODE)
def test_truncated_stream_is_tagged_not_shortened(encoding):
    cut = ENCODE[encoding](PLAIN)[:-3]
    assert render(cut, encoding) == as_base64(cut)


@pytest.mark.parametrize("encoding", [*ENCODE, "compress"])
def test_undecodable_body_is_tagged_even_when_it_reads_as_text(encoding):
    assert render(b"not compressed", encoding) == as_base64(b"not compressed")


def test_gzip_bytes_without_the_header_are_not_sniffed():
    wire = gzip.compress(PLAIN)
    assert render(wire) == as_base64(wire)


@pytest.mark.parametrize("encodings", [("gzip, BR",), ("gzip", "br")])
def test_stacked_encodings_unwind_last_applied_first(encodings):
    wire = brotli.compress(gzip.compress(PLAIN))
    assert render(wire, *encodings) == {"content": BODY}


def test_decoded_but_not_text_keeps_the_wire_bytes():
    wire = gzip.compress(b"\xff\xfe\xfd")
    assert render(wire, "gzip") == as_base64(wire)


@pytest.mark.parametrize(
    "content, expected", [(None, None), (b"", ""), (b"event: ping\n", "event: ping\n")]
)
def test_unencoded_bodies(content, expected):
    assert render(content) == {"content": expected}


def test_empty_body_has_nothing_to_decode():
    assert render(b"", "br") == {"content": ""}


def test_imports_without_mitmproxy_or_its_decoders():
    script = (
        "import sys\n"
        "for name in ('mitmproxy', 'brotli', 'zstandard'): sys.modules[name] = None\n"
        "from claude_mitmproxy import traffic_body\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=repo_paths.ROOT / "lib",
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
