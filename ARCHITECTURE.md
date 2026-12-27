# Architecture: Possible -> Plausible -> Probable

This map shows how five AI agents move a service business from "more views are possible" to "more revenue is probable".

## Possible: content that can earn more views

**AI agents:** Content Intel, Content Studio, Video Editor.

- **Content Intel** finds what is working: outlier posts from other creators, and your own posts measured against your own median. Every claim carries the real number and a source link.
- **Content Studio** turns those findings into a weekly plan, scripts in your voice and captions.
- **Video Editor** cuts your raw footage into short vertical videos with captions and a text hook.

At this stage more views are possible, and more revenue is still a guess, because nothing yet connects the content to paid reach or to a check on quality.

## Plausible: winning content becomes ad drafts

**AI agent:** Ads.

- Ads takes your best organic posts, the ones Content Intel marked as winners.
- It turns them into ad angles, hooks, scripts and image briefs in your voice.
- It builds the Meta campaigns and saves them **paused**. It reads the status back and confirms PAUSED.
- Ads never launches, unpauses or spends.

Now the content that already works has a direct path into ads, so more revenue becomes plausible.

## Probable: routing, checks and your approval

**AI agent:** Chief of Staff, working with the quality gate.

- Chief of Staff sends each job to the one AI agent that owns it, with the goal, the file or link, and what done looks like.
- Before you see a script, hook, caption, ad or post, it is checked for AI writing tells with [quality-gate/slop-check.py](quality-gate/slop-check.py). It must end in `PASS`.
- A separate AI grades the draft against [quality-gate/rubric.md](quality-gate/rubric.md). It needs 9/10 or more and no hard fails.
- If routine work cannot reach 9/10 after 2 rewrites, it is logged with its best score and the reason, and it appears in one daily stuck roundup from Chief of Staff.
- Anything posted, sent or spent waits for your yes in your own words. An approval covers only the item you named.

With content and ads checked like that every week, more revenue becomes probable.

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
