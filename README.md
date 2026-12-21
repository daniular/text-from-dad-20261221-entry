# text-from-dad-20261221-entry

One fixed one-liner for make.fun's "Text From Dad" bounty:
a dad troubleshoots the WiFi by unplugging the kitchen.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

The program writes one line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` outside the grader). Standard library only,
no network, deterministic — the same bytes on every run.
