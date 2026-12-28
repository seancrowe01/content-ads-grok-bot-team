# Architecture: the Content + Ads AI Agent Team

This shows how five AI agents take what's in your head and put it in front of your ideal customer, with every draft checked and nothing posted or spent without your yes.

## Content: what's working, written in your voice, cut into reels

**AI agents:** Content Intel, Content Studio, Video Editor.

- **Content Intel** tracks what's already working and pulls the winners with real numbers. It can also research proven content in your niche so you can take inspiration. Every claim carries the real number and a source link.
- **Content Studio** uses your own transcripts, sales calls and WhatsApp voice notes to script the videos in your own voice, saying the stuff you would actually say instead of made-up AI slop. It also writes the weekly plan and the captions.
- **Video Editor** takes your raw footage, cuts every dead pause and builds the reel. It pulls motion styles from other winning creators and makes it pop.

## Ads: competitors, and what's working and what isn't

**AI agent:** Ads.

- Ads researches competitors and keeps a close eye on what's working and what isn't.
- It studies competitor ads in the Meta Ad Library, the organic winners Content Intel marked, and the sales objections you hear, then turns them into ad angles, hooks, scripts and image briefs in your voice.
- It can walk you through screen by screen what button to press.
- It builds the Meta campaigns and saves them **paused**. It reads the status back and confirms PAUSED.
- Ads never launches, unpauses or spends.

## Routing, checks and your approval

**AI agent:** Chief of Staff, working with the quality gate.

- Chief of Staff routes each job to the right AI agent, with the goal, the file or link, and what done looks like.
- An independent AI checks every script for slop with [quality-gate/slop-check.py](quality-gate/slop-check.py). It must end in `PASS`.
- A separate AI grades the draft out of 10 against [quality-gate/rubric.md](quality-gate/rubric.md). If it doesn't hit 9 out of 10, or it has a hard fail, it doesn't reach you.
- If routine work cannot reach 9/10 after 2 rewrites, it is logged with its best score and the reason, and it appears in one daily stuck roundup from Chief of Staff.
- Nothing posts or spends without your yes in your own words. An approval covers only the item you named.

## Flow

```
Content Intel --winners + picks--> Content Studio --approved script--> you record
                                                                        |
                                                                        v
                                                               Video Editor --cut-->
                                                                        |
        Content Intel <--links after posting-- your yes <-- quality gate-+
              |
              +--organic winners--> Ads --paused Meta ad drafts--> quality gate --> your yes
```

## Who can do what

- Content Intel researches and reads results, and it never writes, edits, posts or spends.
- Content Studio writes the plan, scripts and captions, and it posts only after your yes.
- Video Editor cuts video, and it never posts.
- Ads researches ads, writes ad copy and builds paused campaigns, and it never launches or spends.
- Chief of Staff routes work and never does the specialist work, posts or spends.
- You approve every post, launch and spend.

Source: pack rules set by Sean Crowe for this repo, December 2026 (5 AI agents, the 9/10 grade bar, 2 rewrites before the stuck log, the weekly loop).
