# The traffic log's `content`: what each form means

> [!@bukzor] ruled 2026-12-21, sensatim -- a body that is not text says so
> with an explicit encoding tag, never as bare base64; utf-8 is the implicit
> default, so earlier records need no amending; the decoding is chosen from
> `Content-Encoding`, never by sniffing the bytes.

Each line of `log/traffic/*.jsonl` is `{"phase", "data"}`, where `data` is
mitmproxy's state for one request or response. `headers` are stored as
received; `data.content` is the body, rendered by
`lib/claude_mitmproxy/traffic_body.py`:

| `content_encoding` | `content` | meaning |
| --- | --- | --- |
| absent | `null` | mitmproxy had no body to give |
| absent | anything else | the body after undoing its `Content-Encoding`: parsed if it is JSON, else utf-8 text |
| `"base64"` | string | base64 of the wire bytes, untouched |

So a decoded body still sits under `Content-Encoding: gzip` or `br`: the
header says how it travelled, not how it is stored. In a `"base64"` record
nothing has been undone, so the header still applies to the bytes.

A body is `"base64"` when any step fails: an encoding other than gzip, deflate,
br or zstd, a corrupt or truncated stream, or a result that is not utf-8. The
decoding is chosen by the header alone. A partial decode is never stored,
because it would read as the whole answer.

## Legacy brotli records

Records written before 2026-12-21T19:56:58Z never had br decoded, and most of
them don't say so. A record is base64 of brotli bytes, untagged, when all of:

- its `Content-Encoding` is `br`
- it has no `content_encoding`
- `data.timestamp_start < 1797883018`

The time is needed: a later record with that header and no tag is decoded.
Every one of the 136 such records in the shards from 2026-11-18 on decodes
this way to JSON. Old shards are not migrated: each has its `.flow` capture
beside it, and `flow2jsonl.sh` rebuilds a day's records from that with the
current decoding, including any line the old code dropped.

The message of commit e26aaba, which introduced the tag, says "every older
record already conforms" to absent-means-text. These records are the exception.
