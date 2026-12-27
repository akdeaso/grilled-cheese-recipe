# One-Line Recipe for the Perfect Grilled Cheese Sandwich

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/akdeaso/grilled-cheese-recipe/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/akdeaso/grilled-cheese-recipe/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

Entry for the [make.fun](https://make.fun) bounty
[One-Line Recipe for the Perfect Grilled Cheese Sandwich](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b):
one sentence a stranger could cook from.

## The line

> Kewpie mayo edge-to-edge outside thick sourdough, grated sharp cheddar, Gruyère, Dijon inside; lid on low 3 minutes, press, flip uncovered 2 for shattering crust, lava center; dunk in tomato soup.

Why it works: mayo spread edge-to-edge leaves no dry rim, grated cheese
melts before the crust over-browns, the lid traps heat for the first side,
and the uncovered second side re-crisps after the press. The tomato-soup
dunk is part of the recipe, not a side: the shattering crust absorbs it
while the center stays lava-soft.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`,
after validating it is a single line within the 1–200 character gate.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
