---
name: retail-media-minute
description: Generate and publish Mario's weekly Retail Media Minute brief (retail media, agencies, Salesforce, identity, HR tech) to kpm-brief.netlify.app via the dimercu9/kpm-brief repo. Use for "generate my brief/newsletter" or the Monday scheduled run.
---

# Retail Media Minute (weekly)

**Reader:** Mario, Director of Product at Kroger Precision Marketing / 84.51° (Sales Systems on Salesforce Media Cloud, Finance Integrations, Platform User Identity & Authorization), and his team.
**Job:** in 3 minutes, show what changed last week that affects KPM's products, partners or competitors. Fewer, sharper stories beat coverage.

## 1. Set up
1. `add_repo` dimercu9/kpm-brief with access `push`. Clone it with `--depth 1` to `/home/claude/kpm-brief`, following add_repo's instructions.
2. `cd /home/claude/kpm-brief && python3 tools/add_edition.py --status`. This prints:
   - the next edition id (this Monday) and the Mon–Sun window
   - last week's headlines. Don't repeat one unless there is new information.
   - the watchlist. Items due inside the window are your first searches.

## 2. Research (budget: 10–14 searches, at most 6 fetches)
- Use `standard` mode, and send independent searches together in one turn. Use `extended` only when a track comes back empty or stale.
- Start with the watchlist items due in the window. Then run about 2 searches per track: one naming the key companies plus the month and year, and one on a theme.
  - **retail** (Kroger/KPM, Walmart Connect, Amazon Ads, Instacart, Albertsons, Target Roundel). Sources: company IR and newsrooms, PPC Land, Modern Retail, Retail Brew, Digiday, AdExchanger, Adweek, Supermarket News, Adobe.
  - **agency** (Omnicom, Publicis, WPP, Dentsu, Havas). Sources: Ad Age, Adweek, Digiday, MediaPost, Campaign, eMarketer.
  - **sf** (Salesforce, Agentforce, Slack, Data 360, pricing). Sources: Salesforce Newsroom and IR, Salesforce Ben, PPC Land, Constellation Research.
  - **iam** (Entra, Okta, agent identity, phishing-resistant auth). Sources: Microsoft Tech Community and Security blog, Okta, The Hacker News, Help Net Security, Dark Reading.
  - **hr** (Workday, Degreed, Docebo, workforce management). Sources: Workday newsroom and IR, HR Dive, HR Executive, Josh Bersin.
- Fetch a page only to verify a lead you'd score 8 or higher. If it won't open, use the excerpt and flag the story `excerpt`.
- Never fill gaps from memory or invent figures. Write "not disclosed" instead.
- **Freshness is enforced by the script** from each story's `d`:
  - inside the window: full score
  - 8–30 days old: capped at 6
  - over 30 days old: rejected
  Never backfill. Empty tracks are shown automatically as "No fresh items this week".

## 3. Select and score (max 3 per track, about 6–10 total)
- **10:** Kroger or KPM itself, or a material ad-business number or launch from Walmart, Amazon, Instacart, Albertsons or Target.
- **8–9:** clear impact on Mario's domains (Salesforce platform or pricing, agent identity and auth, Workday), or a major agency or partner move with a clear KPM implication.
- **6–7:** useful context, roundups, digests, or secondary or excerpt-only sourcing.
- **Below 6:** leave it out.
- Subtract 1 for excerpt- or headline-only sourcing unless the figures are confirmed elsewhere.

## 4. Write the draft (short is the point)
Write `/tmp/draft.json`:
```json
{"id": "YYYY-MM-DD",
 "top3": ["<=25 words each, most important first: the three things to know"],
 "review": "<=60 words: the week's throughline",
 "watch_add": [{"due": "YYYY-MM-DD or null", "date": "label, e.g. Dec 17", "item": "<=15 words"}],
 "watch_drop": ["text from an item that passed, resolved or went stale"],
 "stories": [{"t": "retail|agency|sf|iam|hr|dreamforce", "cat": "Earnings", "src": "Outlet (citing X)",
   "url": "https://...", "d": "YYYY-MM-DD", "score": 9, "flag": "primary|secondary|excerpt|headline",
   "hed": "<=15 words: the fact, with its number",
   "why": "<=30 words: what it means for KPM specifically",
   "act": "optional, <=12 words: a concrete next step for Mario's team",
   "pts": ["2-4 bullets, <=25 words each: figures, dates, status (GA or preview), what's unconfirmed"]}]}
```
- One idea per bullet. Use numbers, not adjectives.
- Put caveats in `flag` plus at most one bullet.
- Write plain text, never HTML.
- `d` is the publication date. If it's uncertain, use the earliest date you can confirm and set `flag` to `excerpt`.

Run `python3 tools/add_edition.py /tmp/draft.json`. It fills in everything mechanical: colors, score caps, ticker, the empty-track note, and the watchlist carried forward (it drops passed dates and caps at 12). It then builds `site/index.html` and validates it. Fix every ERROR, address WARN lines, and rerun. The same id replaces the earlier version.

## 5. Publish and confirm
```bash
cd /home/claude/kpm-brief && git add -A && git commit -m "Edition YYYY-MM-DD" && git -c push.negotiate=true push origin HEAD:main
```
Netlify deploys from `main` (publish dir `site`, set in netlify.toml). To confirm it's live:
1. Wait about 90 seconds.
2. Use WebFetch on https://kpm-brief.netlify.app/version.txt. It should print the new id.
3. If that URL is refused, WebFetch https://kpm-brief.netlify.app/ and ask for the newest edition date.
4. Retry up to 3 times, 60 seconds apart.

Say "live" only when you have confirmed it. Otherwise say "pushed; live status unconfirmed" and why.

## 6. Notify Mario (8 lines or fewer)
- Line 1: `Live: https://kpm-brief.netlify.app/ · Week of <range> · <N> stories`, or the unconfirmed status.
- The 3 things to know.
- One line naming the empty tracks and any flagged sources.
- No per-track recap: the details and source links are on the cards.
- In a scheduled run, send this with SendUserMessage. Also send a push notification if a PushNotification tool is available.
- Attach `site/index.html` with SendUserFile only if Mario asks.
