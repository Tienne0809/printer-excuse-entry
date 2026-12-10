# The Printer Excuse

[![make.fun](https://make.fun/badge.svg)](https://make.fun)

One excuse for why the printer never works when you need it most — an entry
for [The Printer Excuse Open](https://make.fun/c/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
on make.fun.

## The line

> The printer works all week, then dies the minute something's actually due — I'm convinced it checks my calendar first.

## How it works

`main.py` writes that single line to `/output/entry.txt`. Nothing else.
It is deterministic: every run produces the exact same text.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
