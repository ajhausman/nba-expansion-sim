# NBA Expansion Draft Simulator

Run the Las Vegas and Seattle expansion draft: 30 teams protect, then the two new teams alternate picks.

**Live:** add your URL here

| File | What it is |
|---|---|
| `index.html` | Landing page |
| `board-2029.html` | June 2029 draft, the reported plan (2029-30 season) |
| `board-2028.html` | Scenario: a year sooner |
| `board-2027.html` | Scenario: two years sooner, closest to today's contracts |
| `detroit-boston.html` | What the model expects the Pistons and Celtics to protect and lose |
| `how-it-works.html` | Rules assumed, where the numbers come from, limits |
| `set_analytics.py` | Puts a Cloudflare Web Analytics token into the pages |

Each board is one self-contained HTML file. No build step for visitors, nothing to install.

Three modes: **Solo** (one person, both expansion teams), **Two people** (split protections, one drafts each team; shared screen, or live on
two devices in the claude.ai copy, which uses claude.ai's room feature), and **Group vote** (everyone plays solo, then the group votes team
by team on the protections and again on the draft).

## Assumptions

No expansion draft rules have been published (December 2026). The boards assume 8 protections per team,
one player at most lost per existing team across both new teams (1995), 14 picks each, alternating after a coin flip.
The reported "three second-round picks protects everyone" proposal and an NHL-style exposure minimum are switches, off by default.
Tiers rate current level: the top 10 per team reviewed by hand, a stats rule for the rest. See `how-it-works.html`.

## Regenerating

The boards are generated from a Python pipeline (`players.json` + `controls.json` -> `model.py` -> `build_board.py`) kept in the
author's project, not in this repo. Change a control there and rebuild; never edit the boards by hand.

## Privacy

Pages load Cloudflare Web Analytics, a cookieless visitor counter: page views and rough location, no cookies, no fingerprinting.
Protections and drafts stay in the browser (a live room on the claude.ai copy shares them with the others in that room).

## Legal

Not affiliated with the NBA or any team. Names are used descriptively. No league imagery, logos or photographs. Copyright 2026 ajhausman. All rights reserved, see `LICENSE`.
