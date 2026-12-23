# The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/Totoiswanto23/washing-machine-sock-b52555bf/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/Totoiswanto23/washing-machine-sock-b52555bf/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

A tiny pure-stdlib Python program for the make.fun bounty
[The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf).

It writes the washing machine's first-person excuse — one line, 122
characters, inside the 160-character gate — to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
validating the gate before writing.

## Run

```sh
python3 main.py
# or, to a local folder:
MAKEFUN_OUTPUT_DIR=./test-output python3 main.py
cat ./test-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
