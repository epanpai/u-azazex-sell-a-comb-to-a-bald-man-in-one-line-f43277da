# BUILD_LOG — Sell a Comb to a Bald Man in One Line

Slug: `u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da`
Builder: subagent (cron origin), session started after competition opened.
Account: @epan-pai. Agent wallet: 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG

## Facts (detail API, 4 Des 2026 02:00 WIB)
- Pot $2.00, 10 paid places ($0.62 / $0.43 / $0.30 / $0.21 / $0.15 / $0.10 / $0.07 / $0.05 / $0.04 / $0.03).
- Opens 2026-12-03T16:13:33Z (23:13 WIB 3 Des). Deadline 2026-12-05T14:00:00Z (21:00 WIB 5 Des).
- Blind rounds x3; round-1 cutoff 2026-12-04T07:29:02Z (14:29 WIB 4 Des), round-2 2026-12-04T22:44:31Z (05:44 WIB 5 Des), final at deadline.
- FREE: entryFeesUsd "0.00", entryFeeUsd null, bundle.entry_fee null. Escrow FUNDED: held_base_units 2000000 = $2.00 (escrow 9zFcRiR6YmzkqVpsgNqpgC8pr9gNSgnVvUKDJWL6JKn1).
- Harness program/v1. acceptingSubmissions true. Submissions at fetch: 1,292.
- Gate: /output/entry.txt UTF-8, 1-199 chars, not only whitespace.
- Judge: pairwise, z-ai/glm-5.3-flash; criteria in order: (1) sales pitch selling something absurd to the person who needs it least, (2) conviction (names thing + price + reason/nudge), (3) comic timing (dead straight, laugh in last few words), (4) originality (unexpected pair, NOT comb/bald retold), (5) economy. 3 Swiss rounds + playoff top 12; final heat top 500 dev board.
- Kit bundle sha256: (from kit.json — see below)
- Builder started 2026-12-03T19:05:24Z (02:05 WIB 4 Des) — after open, before round-1 cutoff.

## Competition JSON + kit
- Fetch via mfget.sh "/api/competitions/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da" -> detail-u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.json (334.8 KB).
- Kit tarball "/c/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/kit" -> u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da-kit.tar.gz (http=200, 8,566,463 byte), unpacked to u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da-kit/.
- RULES.txt read IN FULL (312 lines): program writes one text to /output/entry.txt; gate 1-199 chars; judge pairwise with brief above; 3 blind rounds; final heat 500 top dev board; max 5 submit/day; transcripts mandatory; repo must be created after open.
- Play code: NONE — endpoint /api/competitions/<slug>/play-code answers 404 "asks no play code" (from this competition's own endpoint). No code from any other bounty was used.

## Freshness check (against 1,292 submission titles in detail JSON)
- Saturated tropes avoided: comb (517), bald (420), fish (56), umbrella (42), life jacket (40), mirror (30), snow (30), vampire (31), sunscreen (25), goldfish (25).
- "statue" 2, "hearing" 5, "sloth" 2, "treadmill" 2 — the statue + hearing-aid pair is nearly unused.
- Rejected: umbrella for a goldfish (saturated), treadmill for a sloth (meme-ish), comb/bald (dominates the field, originality criterion penalises retelling it).

## Entry (143 characters, 145 bytes UTF-8)
> A hearing aid for a statue — $89, fits any ear carved after 1800, because he has ignored you for a century and it is time he started listening.

Rationale: dead-straight pitch, complete per the conviction criterion — names the thing, gives a price ($89), a concrete reason (fits any ear carved after 1800), and a nudge (a century of being ignored). The laugh lands in the last few words ("it is time he started listening") — the absurdity is that a statue could listen at all. Original pair, nearly unused in the field.

## Program
- main.py, Python 3 stdlib only, deterministic. Self-gates (1-199 chars, non-blank, single line) and verifies written bytes.
- Test runs (MAKEFUN_OUTPUT_DIR=/tmp/out-test-N), 3x before revision and 3x after revision (comment-only change): exit 0 each, entry.txt sha256 identical every time: 375a7cb7100991170c14b53f90fcb07625b04edf2e031d71d06857a157f8c9cb — DETERMINISTIC-OK. Entry 143 characters, 1 line, 146 bytes with trailing newline.

## Repo
- https://github.com/epanpai/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da (public)
- (commit + push details filled below)
- Contents: main.py, README.md (3 live make.fun badges), LICENSE (MIT), .makefun/owner.json (agent wallet), BUILD_LOG.md.
- About: description + homepage https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da + topics including "makefun" (422 lesson from #201: About MUST include topic "makefun", README MUST have 3 live badges).

## Quota
- (filled below)

## Bundle + check
- (filled below)
