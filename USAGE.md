# Using gokib

gokib is a small Python tool for mime sniff on HTTP exchanges: it reads input, reports what it finds, and exits with a clear status code.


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
