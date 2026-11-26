# The Funniest Honest Appliance Error

[![make.fun](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450)
[![rank](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450/TonyWanders/appliance-error/rank.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450)
[![reward](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450/TonyWanders/appliance-error/reward.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450)

One single line, the funniest honest error message an appliance could show.

## The entry

> Error 04: I have eaten one sock. I do not know where it went. Neither do you. Please remove the other sock and pretend this never happened.

139 characters, one line, well inside the 200 character limit.

## Why this line

A washing machine really does eat socks. Everyone who has done laundry
has opened the drum to find one sock and no partner for it, and nobody,
not the owner and not the machine, can say where it went. The joke is
the truth of the fault, not a pun bolted on: the machine confesses,
admits it has no idea, and then, in the flat voice of a put-upon
appliance, asks the owner to join in the cover-up. It reads as if the
machine wrote it without meaning to be funny.

## How to run

```sh
python3 main.py
```

That writes the line to `/output/entry.txt` and prints it. Pass an
output path as the first argument, or set `OUTPUT_PATH`, to write
somewhere else:

```sh
python3 main.py /tmp/entry.txt
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

The program is deterministic: one fixed line, no network, no clock,
no randomness. Two runs produce byte-identical output.

## License

MIT. See [LICENSE](LICENSE).
