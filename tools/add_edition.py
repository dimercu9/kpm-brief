#!/usr/bin/env python3
"""Retail Media Minute: add one weekly edition from a compact draft, then build and check.

  python3 tools/add_edition.py --status        # next id, window, last week's heds, watchlist
  python3 tools/add_edition.py draft.json      # add/replace edition, build site/, validate

The script owns everything mechanical: colors, freshness + score caps, display dates,
ticker, empty-track note, watchlist carry-forward. The draft holds only content.
"""
import datetime as dt, html, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "editions.json")
MAIN = ["retail", "agency", "sf", "iam", "hr"]
LABEL = {"retail": "Retail Media", "agency": "Agency", "sf": "Salesforce", "iam": "Identity",
         "hr": "HR & L&D", "dreamforce": "Dreamforce"}
STYLE = {
 "retail": dict(stripe="#E03E2D", catClr="#991B1B", cbg="#FFF8EC", cbdr="#F5A623", clbl="KPM", clblclr="#C07D00", ctxtclr="#7A5A00"),
 "agency": dict(stripe="#D97706", catClr="#92400E", cbg="#FFFBEB", cbdr="#D97706", clbl="AGY", clblclr="#B45309", ctxtclr="#78350F"),
 "sf":     dict(stripe="#0176D3", catClr="#0176D3", cbg="#EBF4FF", cbdr="#0176D3", clbl="SF", clblclr="#0176D3", ctxtclr="#004D99"),
 "iam":    dict(stripe="#0A7E45", catClr="#0A7E45", cbg="#EDFBF3", cbdr="#0A7E45", clbl="IAM", clblclr="#0A7E45", ctxtclr="#064E27"),
 "hr":     dict(stripe="#6B3FA0", catClr="#6B3FA0", cbg="#F5EEFF", cbdr="#6B3FA0", clbl="HR", clblclr="#6B3FA0", ctxtclr="#3B1A6B"),
 "dreamforce": dict(stripe="#00A1E0", catClr="#0070A8", cbg="#E8F6FC", cbdr="#00A1E0", clbl="DF", clblclr="#0070A8", ctxtclr="#063B5A"),
}
FLAGS = {"primary", "secondary", "excerpt", "headline"}
LIMITS = {"hed": 18, "why": 35, "act": 15, "pt": 30, "top": 30, "review": 70}
MAX_PER_TRACK, WATCH_MAX = 3, 12

warns, errors = [], []
def D(s): return dt.date.fromisoformat(s)
def esc(s): return html.escape((s or "").strip(), quote=False)
def words(s): return len((s or "").split())
def cap(name, text, lim, where):
    if words(text) > lim: warns.append(f"{where}: {name} is {words(text)} words (limit {lim})")
def monday(d): return d - dt.timedelta(days=d.weekday())
def load(): return json.load(open(DATA))

def status():
    eds = sorted(load(), key=lambda e: e["id"], reverse=True); last = eds[0]
    eid = monday(dt.date.today())
    print(f"last edition: {last['id']}   next id: {eid}   window: {eid - dt.timedelta(7)} .. {eid - dt.timedelta(1)}")
    print("last week's headlines (don't repeat unless there is new information):")
    for k, arr in last["tracks"].items():
        for s in arr: print(f"  [{k}] {s['hed']}")
    print("watchlist carried forward (items due in the window = search these first):")
    for w in last.get("watchlist", []): print(f"  {w.get('due') or 'TBD':10}  {w['date']}: {w['item']}")

def build_edition(dr, prev):
    eid = D(dr["id"]); start, end = eid - dt.timedelta(7), eid - dt.timedelta(1)
    tracks = {k: [] for k in MAIN}
    for i, s in enumerate(dr.get("stories", [])):
        where = f"story {i+1} ({s.get('hed','')[:40]})"
        t = s.get("t")
        if t not in STYLE: errors.append(f"{where}: unknown track {t!r}"); continue
        for f in ("src", "url", "d", "score", "hed", "why", "pts"):
            if not s.get(f): errors.append(f"{where}: missing {f}")
        if errors: continue
        d = D(s["d"]); age = (eid - d).days
        if age < 0: errors.append(f"{where}: date {d} is after the edition date"); continue
        if age > 30: warns.append(f"{where}: {age} days old, excluded (>30 days)"); continue
        fresh = d >= start
        score = int(s["score"]) if fresh else min(int(s["score"]), 6)
        if not fresh: warns.append(f"{where}: {age} days old, outside the window, score capped at 6")
        flag = s.get("flag", "primary")
        if flag not in FLAGS: errors.append(f"{where}: flag must be one of {sorted(FLAGS)}"); continue
        cap("hed", s["hed"], LIMITS["hed"], where); cap("why", s["why"], LIMITS["why"], where)
        cap("act", s.get("act"), LIMITS["act"], where)
        if not 1 <= len(s["pts"]) <= 4: warns.append(f"{where}: use 2-4 bullets")
        for p in s["pts"]: cap("bullet", p, LIMITS["pt"], where)
        rec = dict(STYLE[t])
        pts = [esc(p) for p in s["pts"]]
        rec.update(cat=esc(s.get("cat") or LABEL[t]), src=esc(s["src"]), url=s["url"], d=s["d"],
                   date=d.strftime("%b %-d, %Y"), fresh=fresh, score=score,
                   sclr="#DC2626" if score >= 9 else "#D97706", flag=flag,
                   hed=esc(s["hed"]), ctxt=esc(s["why"]), act=esc(s.get("act")), pts=pts, sum=" ".join(pts))
        tracks.setdefault(t, []).append(rec)
    for k in list(tracks):
        tracks[k].sort(key=lambda r: -r["score"])
        if len(tracks[k]) > MAX_PER_TRACK:
            warns.append(f"track {k}: {len(tracks[k])} stories, keeping top {MAX_PER_TRACK}")
            tracks[k] = tracks[k][:MAX_PER_TRACK]
    allst = sorted(((k, r) for k, a in tracks.items() for r in a), key=lambda x: -x[1]["score"])
    top3 = dr.get("top3", [])
    if not 1 <= len(top3) <= 3: warns.append("top3: give 1-3 items")
    for x in top3: cap("top3 item", x, LIMITS["top"], "top3")
    cap("review", dr.get("review"), LIMITS["review"], "review")

    # watchlist: carry forward, drop passed/resolved, add new, sort, cap
    drops = [x.lower() for x in dr.get("watch_drop", [])]
    wl = []
    for w in (prev.get("watchlist", []) if prev else []):
        if w.get("due") and D(w["due"]) < eid: continue
        if any(x in w["item"].lower() for x in drops): continue
        wl.append(w)
    for w in dr.get("watch_add", []):
        due = w.get("due")
        label = w.get("date") or (D(due).strftime("%b %-d") if due else "TBD")
        wl = [x for x in wl if x["item"].lower() != w["item"].lower()]
        wl.append({"date": esc(label), "item": esc(w["item"]), "due": due})
    # soonest (within ~4 months) first, then open TBD items, then far-off dates; overflow drops from the end
    soon = (eid + dt.timedelta(120)).isoformat()
    wl.sort(key=lambda w: (0 if w.get("due") and w["due"] <= soon else 1 if not w.get("due") else 2, w.get("due") or ""))
    if len(wl) > WATCH_MAX:
        warns.append("watchlist over 12, dropped: " + "; ".join(w["item"][:40] for w in wl[WATCH_MAX:]))
        wl = wl[:WATCH_MAX]

    return {
        "id": dr["id"], "date": eid.strftime("%B %-d, %Y"),
        "weekRange": f"{start.strftime('%b %-d')} - {end.strftime('%b %-d')}", "dayName": "Weekly",
        **({"special": dr["special"]} if dr.get("special") else {}),
        "storyCount": len(allst), "top3": [esc(x) for x in top3], "review": esc(dr.get("review")),
        "ticker": [esc(f"{LABEL[k]}: {html.unescape(r['hed'])}".upper()) for k, r in allst[:6]],
        "empty": [LABEL[k] for k in MAIN if not tracks.get(k)],
        "watchlist": wl, "tracks": tracks,
    }

def main(path):
    dr = json.load(open(path))
    eds = [e for e in load() if e["id"] != dr["id"]]
    eds.sort(key=lambda e: e["id"], reverse=True)
    prev = next((e for e in eds if e["id"] < dr["id"]), None)
    ed = build_edition(dr, prev)
    for w in warns: print("WARN ", w)
    if errors:
        for e in errors: print("ERROR", e)
        sys.exit(1)
    eds.insert(0, ed); eds.sort(key=lambda e: e["id"], reverse=True)
    json.dump(eds, open(DATA, "w"), ensure_ascii=True, indent=1)
    subprocess.run([sys.executable, os.path.join(ROOT, "build.py")], check=True)
    subprocess.run(["node", os.path.join(ROOT, "tools", "check.js"), dr["id"]], check=True)
    print(f"OK {ed['id']}: {ed['storyCount']} stories, empty: {', '.join(ed['empty']) or 'none'}, watchlist {len(ed['watchlist'])}")

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    status() if sys.argv[1] == "--status" else main(sys.argv[1])
