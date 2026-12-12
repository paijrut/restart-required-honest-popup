# Restart Required to Update: The Honest One-Line Popup

An entry for [make.fun](https://make.fun)'s bounty *Restart Required to Update: The Honest One-Line Popup*.

The program writes one plain-text line — the brutally honest "Restart Required to Install Updates"
popup that lands mid-work — to `/output/entry.txt`, at most 199 characters.

## The line

> Restart Required to Install Updates. This closes 47 tabs, including the one your boss wants in 10 minutes. 'Later' saves nothing and this is the 11th time we've asked since Tuesday. Restarting in 5.

## Run

```sh
MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py   # writes ./out/entry.txt
```

Reads `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` (defaults `/input`, `/output`), chmods its
output `0644`, and produces byte-identical output on every run.

## License

MIT — see [LICENSE](LICENSE).
