# gokib

gokib is a small Python tool for mime sniff on HTTP exchanges: it reads input, reports what it finds, and exits with a clear status code.

gokib: compact http utility for mime sniff (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/gokib/releases)
- [Wiki](https://github.com/fehoz/gokib/wiki)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: a CORS preflight is only sent for non-simple methods or headers, and Vary: Origin is needed when the allowed origin depends on the request.

## Install

```sh
pip install git+https://github.com/fehoz/gokib
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m gokib input.http
```

Or from code:

```python
from main import run

status = run(["--report", "data.http"])
print(status)
```

Exit status is 0 when every request passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--stdin` | read from standard input instead of a file |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--max N` | stop after N requests |
| `--quiet` | print nothing, only set the exit code |

## Edge cases it handles

- A 304 response carries no body, so validators matter.
- Access-Control-Allow-Origin cannot be '*' when credentials are included.
- Header names are case-insensitive but some proxies still mangle them.

## FAQ

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.


## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

A CORS preflight is only sent for non-simple methods or headers. Vary: Origin is needed when the allowed origin depends on the request. A 304 response carries no body, so validators matter. Access-Control-Allow-Origin cannot be '*' when credentials are included. Header names are case-insensitive but some proxies still mangle them. Redirects drop or keep the method depending on the status code.

## Example report

```
gokib: request 1: warn - a CORS preflight is only sent for non-simple methods or head
gokib: request 2: ok - Vary: Origin is needed when the allowed origin depends on th
gokib: request 3: fix - a 304 response carries no body, so validators matter
gokib: request 4: ok - Access-Control-Allow-Origin cannot be '*' when credentials a
gokib: request 5: ok - header names are case-insensitive but some proxies still man
gokib: request 6: warn - redirects drop or keep the method depending on the status co
gokib: request 7: warn - a CORS preflight is only sent for non-simple methods or head
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. The parser never guesses silently; it reports ambiguity. Defaults are strict; flags relax them.

## Changelog

- unreleased: initial version.
