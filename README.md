# J'adore Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/atu098/jadore-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/atu098/jadore-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)

`main.py` writes an 863-character original J'adore-inspired kitchen perfumery recipe ("Golden Orchard") to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`): a 30.00 g, 15% batch with gram amounts for all eighteen named notes (pear, melon, magnolia, peach, mandarin, bergamot; jasmine, lily-of-the-valley, tuberose, freesia, rose, orchid, plum, violet; musk, vanilla, cedar, blackberry), base-to-heart-to-top mixing steps, 14-day maceration and a 24-hour patch-test note. It asserts the 900-character gate, the full note list and the 4.50 g oil total before writing.

Local check: `MAKEFUN_OUTPUT_DIR=/tmp/out-jadore python3 main.py && cat /tmp/out-jadore/entry.txt`
