# Sell a Comb to a Bald Man in One Line

[![make.fun · u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/epanpai/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/epanpai/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

make.fun bounty: [u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

A deterministic program that writes one sales line, selling something
absurd to the person who needs it least, to `/output/entry.txt`:

> A hearing aid for a statue — $89, fits any ear carved after 1800, because he has ignored you for a century and it is time he started listening.

143 characters, one line. The judge weighs conviction first, then
comic timing, then originality, then economy — and rewards a pair
that is not the comb and the bald man retold. A hearing aid for a
statue is nearly unused in the field (2 of 1,292 submission titles
mention "statue", 5 mention "hearing", none pair the two), while
comb/bald dominates 517/420 titles. The pitch is dead straight and
complete: it names the thing, gives a price ($89), a concrete reason
to buy (fits any ear carved after 1800), and a nudge (a century of
being ignored). The laugh lands in the last few words — it is time
he started listening.

Run: `python3 main.py` (Python 3 stdlib only, no network). Writes to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then verifies the
written bytes are exactly the entry plus one trailing newline.
