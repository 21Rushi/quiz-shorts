#!/usr/bin/env python3
"""Find planned Shorts that repeat something already on the channel.

Checks every upcoming entry in studio/auto_shorts.json (date >= --from, default today IST) against:
  1. studio/posted.json          - every non-quiz Short already uploaded (topic, title, facts)
  2. questions.json, hard_questions.json - quiz answers already shown to viewers
  3. the other upcoming entries  - the same topic planned twice
Prints every clash and exits 1 if there is any, 0 if the plan is clean.

  python3 studio/check_repeats.py                 # whole upcoming plan
  python3 studio/check_repeats.py --date 2026-12-27   # just one entry (run before making a video)

Run it (a) in the weekly trend planner after editing the plan, (b) at the start of every Flow
Facts / Sunday story run - if the day's entry clashes, replace it with a fresh topic first.
After every upload append a record to studio/posted.json (see add_posted()).
"""
import argparse, datetime as dt, json, os, re, sys
from difflib import SequenceMatcher

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)

STOP = set("""about above after again against also among another anything around because been before being below
between both could does doing down during each every from further have having here into itself just like made make
many more most much never once only other ours over same should since some such than that their them then there these
they this those through under until very were what when where which while whom will with would your yours yourself
comment shocked which facts fact shorts know sound sounds unreal three things really still even years year every
world earth's people called whole long time first ever nearly almost around times inside thing things love surprising
crazy follow shock true story mystery scientists say says scientist think happen happens could might would found""" .split())
GENERIC = set("earth facts world human body space animal animals india science history ocean".split())


_QW = ("invented invent discovered discover known named name called largest biggest smallest longest "
             "highest deepest fastest first most country countries planet animal which state").split()


def stem(w):
    """crude plural/superlative stemmer: lakes->lake, tomatoes->tomato, longest->long"""
    for suf, rep in (("ies", "y"), ("oes", "o"), ("est", ""), ("s", "")):
        if w.endswith(suf) and len(w) - len(suf) >= 4 and not w.endswith("ss"):
            return w[: -len(suf)] + rep
    return w


QWORDS = {stem(w) for w in _QW} | set(_QW)


def toks(s):
    s = re.sub(r"'s\b", "", s.lower().replace(",", ""))
    out = set()
    for w in re.findall(r"[a-z][a-z0-9'\-]+|\d+(?:\.\d+)?", s):
        w = w.strip("'-")
        if re.match(r"\d", w):
            if len(w) >= 3:  # ignore small counts like 3 or 15
                out.add(w)
            continue
        if len(w) < 4 or w in STOP:
            continue
        out.add(stem(w))
    return out


def norm_title(t):
    t = re.sub(r"#\w+|[^\w\s]", " ", t.lower())
    return " ".join(w for w in t.split() if w not in ("shorts", "facts", "3"))


RARE = set()  # words used in at most 2 quiz questions/answers (names like gutenberg, fleming)


def load_quiz():
    qs = []
    for f in ("questions.json", "hard_questions.json"):
        try:
            d = json.load(open(P(f), encoding="utf-8"))
        except FileNotFoundError:
            continue
        for e in d if isinstance(d, list) else d.get("questions", []):
            q, a = e.get("q") or e.get("q_en") or "", e.get("a") or e.get("answer") or ""
            if q and a:
                qs.append((q, str(a), e.get("f") or e.get("fact_en") or ""))
    from collections import Counter
    df = Counter(w for q, a, _ in qs for w in toks(q + " " + a))
    RARE.update(w for w, n in df.items() if n <= 2)
    return qs


def facts_of(e):
    if e.get("kind") == "story":  # a story is one fact: judge the whole script together
        return [" ".join(b["en"] for b in e.get("beats", [])) or e.get("topic", "")]
    return [b["en"] for b in e.get("beats", [])[1:]] or [e.get("topic", "")]


def check(entry, posted, quiz, others):
    hits = []
    et = entry.get("title_en", "")
    etop = toks(entry["topic"].split("(")[0]) - GENERIC
    for p in posted:
        why = None
        if SequenceMatcher(None, norm_title(et), norm_title(p["title"])).ratio() >= 0.7:
            why = "same title"
        else:
            pt = toks(p["topic"]) - GENERIC
            if etop and pt and len(etop & pt) / len(etop | pt) >= 0.5:
                why = f"same topic ({', '.join(sorted(etop & pt))})"
        if why:
            hits.append(f"{why} as posted {p.get('date') or '?'} \"{p['title']}\"")
            continue
        for f in facts_of(entry):
            ft = toks(f)
            for pf in p.get("facts") or []:
                common = (ft & toks(pf)) - GENERIC
                nums = {w for w in common if re.match(r"\d", w)}
                if len(common) >= 3 or (nums and len(common) >= 2):
                    hits.append(f"fact \"{f[:70]}\" repeats posted {p.get('date') or '?'} fact \"{pf[:70]}\"")
    story = entry.get("kind") == "story"
    rare = RARE
    for q, a, qf in quiz:
        at = toks(a) - GENERIC
        for f in facts_of(entry):
            ft = toks(f)
            qo = (toks(q) - GENERIC - QWORDS - at) & ft
            if at and (at <= ft or (len(at) >= 2 and (at & ft) & rare)) and (len(qo) >= 2 or (qo and (not story or len(at) >= 2))):
                hits.append(f"fact \"{f[:70]}\" gives away quiz answer: {q} -> {a}")
            elif qf and not story:  # same fact as the quiz's explanation line
                common = (ft & (toks(qf) | at)) - GENERIC
                words = {w for w in common if not re.match(r"\d", w)}
                if len(words) >= 3 or (len(common) > len(words) and len(words) >= 2):
                    hits.append(f"fact \"{f[:70]}\" repeats quiz fact: {q} -> {a}. {qf[:70]}")
    for o in others:
        if o is entry:
            continue
        ot = toks(o["topic"].split("(")[0]) - GENERIC
        if (etop and ot and len(etop & ot) / len(etop | ot) >= 0.5) or \
                SequenceMatcher(None, norm_title(et), norm_title(o.get("title_en", ""))).ratio() >= 0.7:
            hits.append(f"same topic as planned {o['date']} \"{o.get('title_en')}\"")
    ok = entry.get("repeat_ok") or []  # reviewed false alarms: substrings of hits to ignore
    return [h for h in dict.fromkeys(hits) if not any(o in h for o in ok)]


def add_posted(date, kind, title, topic, facts, youtube=""):
    """Append one uploaded Short to studio/posted.json (call after every upload)."""
    d = json.load(open(P("studio", "posted.json"), encoding="utf-8"))
    d["posted"].insert(0, {"date": date, "kind": kind, "title": title, "youtube": youtube, "topic": topic, "facts": facts})
    json.dump(d, open(P("studio", "posted.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="frm", default=None)
    ap.add_argument("--date", default=None)
    a = ap.parse_args()
    today = (dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30)))).date().isoformat()
    plan = json.load(open(P("studio", "auto_shorts.json"), encoding="utf-8"))
    posted = json.load(open(P("studio", "posted.json"), encoding="utf-8"))["posted"]
    quiz = load_quiz()
    upcoming = [e for e in plan if e["date"] >= (a.frm or today)]
    todo = [e for e in upcoming if not a.date or e["date"] == a.date]
    bad = 0
    for e in todo:
        hits = check(e, posted, quiz, upcoming)
        if hits:
            bad += 1
            print(f"REPEAT {e['date']} {e['kind']}: {e.get('title_en')}")
            for h in hits:
                print("   -", h)
    print(f"{len(todo)} planned Shorts checked, {bad} with repeats.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
