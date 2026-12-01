# Sincerely Not Sorry: A Housecat's One-Line Apology

[![make.fun](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/Hasanrdp/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/Hasanrdp/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

Entry for the [make.fun bounty "Sincerely Not Sorry: A Housecat's One-Line Apology"](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a): one single sentence in which a housecat apologises for knocking a full cup of coffee onto a keyboard — with no genuine regret anywhere in it.

## The line

> I am sorry in the way a cat is sorry: the coffee was in my way, the keyboard was under my paws, and your deadline was the only thing in this house not built to survive me.

171 characters, one sentence, written from the cat's point of view. The apology is a formality: the cat takes no blame, offers no repair, and treats the spill as an inevitability — the deadline simply was not built to survive a cat. The concrete feline details (the coffee in the way, the keyboard under the paws) carry it, and the punchline lands in the final words.

## How it works

`main.py` is pure Python standard library and fully deterministic. The line is a constant in the program; the program pins its exact output bytes (171 bytes, SHA-256 `193a73ffa951447b21acf42957f93a43cd0a8d8d2dc1b71a411ff41997ad8a58`), verifies them before writing, writes them to `/output/entry.txt`, reads the file back, and verifies the written bytes again before printing anything.

Run it locally with a scratch output path:

```sh
MAKEFUN_OUTPUT=/tmp/trial/entry.txt python3 main.py
```

On the grader the default `/output/entry.txt` is used. The program never deletes the output directory; it only creates it when missing and writes the one file inside it.

## Files

- `main.py` — the entry program
- `.makefun/owner.json` — the payout wallet that proves this repository is the entrant's
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
