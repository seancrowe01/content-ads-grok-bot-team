# Content + Ads AI Agent Team

Five Grok Bot AI agents that run content and Meta ads for a service business, with one goal: more leads and more revenue. Every draft is checked before you see it, and nothing is posted or spent until you say yes.

## The idea: a team that takes what's in your head

What you need is a team that can take what's in your head and put it in front of your ideal customer. And you don't need an agency in 2027.

- **Content Intel** tracks what's already working and pulls the winners with real numbers. It can also research proven content in your niche so you can take inspiration.
- **Content Studio** uses your own transcripts, sales calls and WhatsApp voice notes to script the videos in your own voice, saying the stuff you would actually say instead of made-up AI slop.
- **Video Editor** takes your raw footage, cuts every dead pause and builds the reel. It pulls motion styles from other winning creators and makes it pop.
- **Ads** researches competitors and keeps a close eye on what's working and what isn't. It can even walk you through screen by screen what button to press.
- **Chief of Staff** routes each job to the right AI agent, and an independent AI checks every script for slop and grades it out of 10. If it doesn't hit 9 out of 10, it doesn't reach you. Nothing posts or spends without your yes.

## The five AI agents

- [Content Intel](agents/01-content-intel.md) tells you what is working in short-form content, with real numbers and a source link for every claim.
- [Content Studio](agents/02-content-studio.md) turns the weekly plan into scripts and captions that wait for your yes.
- [Video Editor](agents/03-video-editor.md) cuts your raw footage into short vertical videos with captions and a text hook.
- [Ads](agents/04-ads.md) turns your best organic posts into ad angles and builds Meta campaigns paused for your approval.
- [Chief of Staff](agents/05-chief-of-staff.md) routes each job to the right AI agent, chases anything stuck, and brings you only decisions and approvals.

## Architecture

```
                         YOU
                          |
              +-----------+-----------+
              |    Chief of Staff     |   routes jobs, chases stuck work,
              |  routing + stuck log  |   sends one daily stuck roundup
              +-----------+-----------+
                          |
   +--------------+  +----+---------+  +--------------+  +------------------+
   | Content      |->| Content     |->| Video        |  | Ads              |
   | Intel        |  | Studio      |  | Editor       |->| organic winners  |
   | what works   |  | scripts     |  | cuts         |  | -> paused Meta   |
   +--------------+  +-------------+  +--------------+  | ad drafts        |
                                                        +--------+---------+
                                                                 |
                                                                 v
              +------------------------------------------------------+
              | Quality gate: slop check -> separate grader (9/10+)  |
              | -> stuck log if it misses twice -> your yes          |
              +------------------------------------------------------+
                          |
                          v
              Nothing is posted or spent until you say yes
```

## How the quality gate works

1. The draft is checked for common AI writing tells: em dashes, hype phrases, contrast framing that pivots on the word but, and numbers with no source. It ends in `PASS` or `FAIL`. See [quality-gate/slop-check.py](quality-gate/slop-check.py).
2. A different AI, one that did not write the draft, scores it out of 10 against [quality-gate/rubric.md](quality-gate/rubric.md). It needs 9/10 or more and no hard fails.
3. If a draft scores under 9/10, it is rewritten. If routine work still misses after 2 rewrites, it goes in a stuck log instead of reaching you.
4. Anything that posts, sends or spends waits for your approval in your own words.

## 5-minute quickstart

1. Get the files:
   ```bash
   git clone https://github.com/seancrowe01/content-ads-grok-bot-team
   cd content-ads-grok-bot-team
   ```
2. In Grok Bot, create five AI agents named Content Intel, Content Studio, Video Editor, Ads and Chief of Staff.
3. Open each file in `agents/` and paste the block under "Paste this into the AI agent" into that AI agent's instructions.
4. Check Python 3 is installed, then test the slop check:
   ```bash
   python3 quality-gate/slop-check.py agents/01-content-intel.md
   ```
5. Ask Chief of Staff: "Plan this week's content and ads loop using workflows/weekly-content-to-ads-loop.md."

## What's in this repo

- `README.md`: this overview.
- [ARCHITECTURE.md](ARCHITECTURE.md): how the five AI agents fit together, who does what, and where your yes sits.
- `agents/`: five ready-to-paste AI agent blueprints.
- [workflows/weekly-content-to-ads-loop.md](workflows/weekly-content-to-ads-loop.md): the weekly cadence from organic winners to paused Meta ad drafts.
- `quality-gate/`: the grading rubric and the slop check script.
- `LICENSE` holds the MIT license text.

## License

MIT License, Copyright (c) 2026 Sean Crowe.

Source: pack rules set by Sean Crowe for this repo, December 2026 (5 AI agents, the 9/10 grade bar, 2 rewrites before the stuck log, the weekly loop).
