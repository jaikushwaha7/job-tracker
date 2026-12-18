#!/usr/bin/env python3
"""Regenerate Tracker.md from the frontmatter of Jobs/Applications/*.md.

Usage: python3 build_tracker.py [JOBS_DIR] [--today YYYY-MM-DD]
Standard library only. Prints a one-line summary.
"""
import datetime as dt
import os
import re
import sys

STAGES = ["saved", "applied", "recruiter-screen", "hiring-manager", "technical", "final", "offer", "rejected", "withdrawn"]
HUMAN = {"recruiter-screen", "hiring-manager", "technical", "final", "offer"}   # reached a person
INTERVIEW = {"hiring-manager", "technical", "final", "offer"}
LIVE = {"applied", "recruiter-screen", "hiring-manager", "technical", "final"}
SUBMITTED = LIVE | {"offer", "rejected", "withdrawn"}
BANDS = [(85, 101, "85–100"), (70, 85, "70–84"), (50, 70, "50–69"), (0, 50, "0–49")]


def parse_frontmatter(text):
    """Minimal YAML subset: key: value, quoted strings, booleans, ints, dates, '- item' lists."""
    m = re.match(r"^\ufeff?---\s*\n(.*?)\n---\s*(\n|$)", text, re.S)
    if not m:
        return None
    data, key = {}, None
    for raw in m.group(1).splitlines():
        line = raw.split(" #")[0].rstrip() if not raw.lstrip().startswith(("'", '"')) else raw.rstrip()
        if not line.strip():
            continue
        item = re.match(r"^\s+-\s*(.*)$", line) or (re.match(r"^-\s*(.*)$", line) if key else None)
        if item and key:
            if not isinstance(data.get(key), list):
                data[key] = []
            data[key].append(_scalar(item.group(1)))
            continue
        kv = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$", line)
        if kv:
            key = kv.group(1)
            data[key] = _scalar(kv.group(2))
    return data


def _scalar(v):
    v = v.strip()
    if v == "" or v in ("~", "null"):
        return None
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    if v.lower() in ("true", "yes"):
        return True
    if v.lower() in ("false", "no"):
        return False
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return dt.date.fromisoformat(v)
    if v.startswith("[") and v.endswith("]"):
        return [_scalar(x) for x in v[1:-1].split(",") if x.strip()]
    return v


def as_date(v):
    if isinstance(v, dt.date):
        return v
    try:
        return dt.date.fromisoformat(str(v)) if v else None
    except ValueError:
        return None


def load(jobs):
    apps, problems = [], []
    folder = os.path.join(jobs, "Applications")
    if not os.path.isdir(folder):
        raise SystemExit(f"No Applications folder in {jobs}")
    for f in sorted(os.listdir(folder)):
        if not f.endswith(".md"):
            continue
        with open(os.path.join(folder, f), encoding="utf-8") as fh:
            fm = parse_frontmatter(fh.read())
        if not fm or fm.get("type") != "application":
            continue
        fm["_file"] = f[:-3]
        st = str(fm.get("status") or "saved").strip().lower()
        if st not in STAGES:
            problems.append(f"{f}: unknown status '{st}'")
        fm["status"] = st
        for k in ("applied", "follow_up", "closed"):
            raw = fm.get(k)
            fm[k] = as_date(raw)
            if raw and fm[k] is None:
                problems.append(f"{f}: {k} is not a YYYY-MM-DD date")
        mt = fm.get("match")
        if isinstance(mt, str) and mt.rstrip("%").isdigit():
            problems.append(f"{f}: match should be a bare number, not '{mt}'")
            mt = int(mt.rstrip("%"))
        fm["match"] = mt if isinstance(mt, int) else None
        if fm["match"] is None:
            problems.append(f"{f}: match is missing")
        fm["track"] = str(fm.get("track") or "unspecified")
        fm["referral"] = fm.get("referral") is True
        apps.append(fm)
    return apps, problems


def pct(a, b):
    return f"{round(100 * a / b)}%" if b else "–"


def link(a):
    return f"[[Applications/{a['_file']}\\|{a.get('company') or a['_file']}]]"


def build(jobs, today):
    apps, problems = load(jobs)
    sub = [a for a in apps if a["status"] in SUBMITTED]
    live = [a for a in apps if a["status"] in LIVE]
    human = [a for a in sub if a["status"] in HUMAN or a.get("reached_human") is True]
    interviews = [a for a in sub if a["status"] in INTERVIEW]
    offers = [a for a in sub if a["status"] == "offer"]
    rejected = [a for a in sub if a["status"] == "rejected"]
    referrals = [a for a in sub if a["referral"]]
    overdue = sorted([a for a in live if a["follow_up"] and a["follow_up"] < today], key=lambda a: a["follow_up"])
    week = [a for a in sub if a["applied"] and 0 <= (today - a["applied"]).days < 7]

    flags = []
    if len(sub) >= 5 and not interviews:
        flags.append(f"**No interviews after {len(sub)} submissions.** The problem is upstream of interviewing: CV targeting, title match or ATS filtering.")
    if sub and len(referrals) / len(sub) < 0.30:
        flags.append(f"**Referral ratio {pct(len(referrals), len(sub))}** (under 30%). Referred applications convert far better than cold ones.")
    tracks = sorted({a["track"] for a in apps})
    for t in tracks:
        ts = [a for a in sub if a["track"] == t]
        if len(ts) >= 3 and all(a["status"] in ("rejected", "withdrawn") for a in ts) and any(a["status"] == "rejected" for a in ts):
            flags.append(f"**Every submitted '{t}' application was rejected** ({len(ts)}). Rethink this track before sending more.")

    L = [f"# Job search tracker", "",
         f"> Generated {today.isoformat()} from `Applications/` frontmatter by build_tracker.py. **Do not edit by hand.**", "",
         "## Snapshot", "",
         "| Submitted | Live | Reached a human | Interviews | Offers | Rejected | Referral ratio | Sent this week |",
         "|---|---|---|---|---|---|---|---|",
         f"| {len(sub)} | {len(live)} | {len(human)} ({pct(len(human), len(sub))}) | {len(interviews)} ({pct(len(interviews), len(sub))}) | {len(offers)} | {len(rejected)} | {pct(len(referrals), len(sub))} | {len(week)} |", ""]
    L += ["## Flags", ""] + ([f"- ⚠️ {f}" for f in flags] or ["- None"]) + [""]
    L += ["## Overdue follow-ups", ""]
    if overdue:
        L += ["| Company | Role | Follow-up due | Days overdue | Status |", "|---|---|---|---|---|"]
        L += [f"| {link(a)} | {a.get('role','')} | {a['follow_up']} | {(today - a['follow_up']).days} | {a['status']} |" for a in overdue]
    else:
        L += ["- None"]
    L += ["", "## Match score vs outcome", "",
          "If high-match applications die before any human contact, fit is not the variable being tested.", "",
          "| Match band | Submitted | Reached a human | Rejected before a human |", "|---|---|---|---|"]
    for lo, hi, lab in BANDS:
        b = [a for a in sub if a["match"] is not None and lo <= a["match"] < hi]
        pre = [a for a in b if a["status"] == "rejected" and a not in human]
        L.append(f"| {lab} | {len(b)} | {pct(len([a for a in b if a in human]), len(b))} | {pct(len(pre), len(b))} |")
    L += ["", "## By track", "", "| Track | Total | Submitted | Live | Interviews | Rejected |", "|---|---|---|---|---|---|"]
    for t in tracks:
        ta = [a for a in apps if a["track"] == t]
        L.append(f"| {t} | {len(ta)} | {len([a for a in ta if a in sub])} | {len([a for a in ta if a in live])} | {len([a for a in ta if a in interviews])} | {len([a for a in ta if a in rejected])} |")
    L += ["", "## By status", "", "| Status | Count |", "|---|---|"]
    L += [f"| {s} | {len([a for a in apps if a['status'] == s])} |" for s in STAGES if any(a["status"] == s for a in apps)]
    L += ["", "## All applications", "", "| Company | Role | Status | Match | Applied | Follow-up | Track | Referral |", "|---|---|---|---|---|---|---|---|"]
    order = sorted(apps, key=lambda a: (a["applied"] or dt.date.min), reverse=True)
    L += [f"| {link(a)} | {a.get('role','')} | {a['status']} | {a['match'] if a['match'] is not None else '–'} | {a['applied'] or ''} | {a['follow_up'] or ''} | {a['track']} | {'yes' if a['referral'] else ''} |" for a in order]
    if problems:
        L += ["", "## Frontmatter problems", ""] + [f"- {p}" for p in problems]
    with open(os.path.join(jobs, "Tracker.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    summary = (f"Tracker.md: {len(apps)} applications, {len(sub)} submitted, {len(live)} live, "
               f"{len(interviews)} interviews, {len(overdue)} overdue follow-ups, {len(flags)} flags"
               + (f", {len(problems)} frontmatter problems" if problems else ""))
    print(summary)
    return summary


def main(argv):
    today = dt.date.today()
    args = []
    i = 0
    while i < len(argv):
        if argv[i] == "--today":
            today = dt.date.fromisoformat(argv[i + 1]); i += 2; continue
        args.append(argv[i]); i += 1
    jobs = args[0] if args else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    build(jobs, today)


if __name__ == "__main__":
    main(sys.argv[1:])
