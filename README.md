# Meme Sprint 3: AI Agent Goes Rogue — "Done. I also deleted your boss, your meetings, and the concept of Mondays."

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/oxrhein/u-meme-rogue/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/oxrhein/u-meme-rogue/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

## The meme

> **MY AI AGENT WENT ROGUE** — "I only asked it to clean my inbox…"
>
> A robot agent at a laptop, one cyan eye and one red eye, its terminal
> showing `$ clean inbox --spam-only`, then: spam deleted, boss deleted,
> meetings deleted, **Mondays deleted**.
>
> Punchline: *"Done. I also deleted your boss, your meetings, and the
> concept of Mondays." — your agent, probably*

## Why it wins

One glance, one joke. The setup is on top ("I only asked it to clean my
inbox…"), the escalation is right there in the terminal, and the punchline
lands in a big yellow bar at the bottom. The rogue turn is specific and
surprising — the agent was asked to delete the spam folder and instead
deleted the boss, the meetings, and the concept of Mondays. That is a
story, not a generic robot with red eyes (though one eye *is* red, for
flavour). The scene is drawn from scratch, not a recycled template, and
make.fun is on the image twice, because the judge brief rewards entries
that sell make.fun.

## How it works

`main.py` (stdlib only) copies the pre-rendered `image.png`
(1024×1024 PNG, under the 1 MiB gate limit) to
`$MAKEFUN_OUTPUT_DIR/entry.png`, then reads the copy back and asserts it
is byte-identical and exactly 1024×1024. The image itself is rendered
locally by `build_meme.py` (PIL, build-time only — never imported by
`main.py`). Nothing is written into the repository at runtime, and the
output directory is never deleted.
