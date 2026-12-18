---
name: job-tracker
description: Log, update and review job applications in an Obsidian job vault, and regenerate a plain-Markdown Tracker.md dashboard. Use when the user says they applied for a job, shares a job posting URL to log, reports a rejection, interview or offer, asks what needs following up, asks to update or refresh the tracker, asks for a weekly review, or asks about their job search funnel.
---

# Job tracker

Maintains a job-search folder inside an Obsidian vault (usually `<Vault>/Jobs`).

## Find the folder first

Look for a `Jobs/` folder with an `Applications/` subfolder in the folders connected to this session. If none is reachable, ask the user where their vault is and request access to it before doing anything else. If they have no job folder yet, offer to create the structure below.

## Folder structure

```
Jobs/
  Tracker.md                 GENERATED: plain Markdown dashboard, no plugins needed. Never hand-edit.
  Applications/*.md          One note per application; YAML frontmatter is the source of truth
  Achievement Bank.md        STAR stories (optional)
  Networking Log.md          Outreach and referral conversations (optional)
  Target Companies.md        Dream / realistic / easy tiers (optional)
```

New applications start from `references/application-template.md`.

## The golden rule

**Frontmatter is the only source of truth.** `Tracker.md` is generated output, so editing it is pointless: it gets overwritten. To change what the tracker shows, change the frontmatter in the application note, then regenerate.

## Regenerating the tracker

Rebuild `Tracker.md` after *any* change to an application note, and whenever the user asks to update or refresh the tracker. Follow `references/tracker-spec.md` exactly: it defines every section, count and flag.

- Read the frontmatter of every note in `Applications/`, compute the numbers **in code** (never in your head), and overwrite `Tracker.md` in one write.
- If the user has the standalone `build_tracker.py` from this plugin's GitHub repository on their computer, you may run it instead (`python3 build_tracker.py "<path to Jobs folder>"`); it implements the same spec.
- Report a one-line summary (applications, submitted, live, interviews, overdue follow-ups, flags), not the whole file.

## Frontmatter schema: this is the contract

Every file in `Applications/` must open with:

```yaml
---
type: application
company: "Acme"
role: "Senior Data Analyst"
location: "Berlin"
url: "https://..."
status: applied
applied: 2026-07-29
follow_up: 2026-08-07
closed:
track: senior
resume: "Resume_Acme.docx"
cover_letter: true
referral: false
match: 72
tags:
  - job/application
---
```

- `type: application`: the tracker skips any note without this
- `status`: `saved` · `applied` · `recruiter-screen` · `hiring-manager` · `technical` · `final` · `offer` · `rejected` · `withdrawn`
- `track`: any consistent label (`senior`, `working-student`, `contract`…). The tracker groups by it
- `follow_up`: 7 business days after `applied`, unless research shows the company's process is faster. Then use that and note why
- `closed`: set only for `rejected` / `withdrawn` / `offer`
- `match`: integer 0–100, no `%` sign. Always set it: the tracker uses it to show whether rejections correlate with fit, the most useful signal in the whole system
- Dates are bare `YYYY-MM-DD`, never quoted
- Filename: `Company - Short Role.md`

Getting frontmatter wrong silently breaks the tracker. Verify before finishing.

## Workflows

### "I applied for <job>" / user shares a posting URL

1. Fetch the posting. If the URL resolves to a company page rather than the specific job, say so; do not invent requirements.
2. Research the company: size, business model, recent news, employer-review rating, and **reported hiring-process length** (this sets a realistic follow-up date).
3. Create `Applications/<Company> - <Role>.md` from the template with complete frontmatter, including `match`.
4. Fill the qualification check honestly. Mark partial matches `[~]` and gaps `[ ]`.
5. Write a **Known risks** section, ranked. Be direct about work authorisation, language, overqualification, seniority mismatch and domain gaps.
6. Add positioning notes: which CV bullets to foreground, which to cut.
7. Regenerate the tracker.
8. Report the match score and the single biggest risk.

### "X rejected me" / any status change

1. Update `status`, and `closed` if terminal.
2. Append a dated row to the Timeline table, with how many days elapsed and whether a human was ever reached.
3. Add to **Lessons learned**. The key question: *did this die before or after a human conversation?* Before means CV, ATS or authorisation; after means preparation or fit.
4. Regenerate the tracker.
5. Report what the pattern now says, not just the update.

### "Update the tracker" / "what needs following up?"

Regenerate, then report the snapshot numbers and anything overdue. Offer to draft the follow-up messages.

### Weekly review

Regenerate first. Then report applications sent this week, live count, interviews reached, referral ratio and overdue follow-ups. Diagnose, and name the **one** highest-leverage change, not a list of ten.

## Diagnosis rules

Interviews generated is the metric, not applications sent.

| Symptom | Real problem |
|---|---|
| Applications, no responses | CV targeting and ATS keywords |
| Responses, no interviews | Networking and referrals |
| Interviews, no offers | Preparation and storytelling |
| Final rounds, no offers | Negotiation and communication |

The tracker flags three things automatically: zero interviews after 5+ submissions, a referral ratio under 30%, and any track where every submitted application was rejected. When a flag fires, explain what it means rather than restating it.

**The strongest signal is match score versus outcome.** If high-match applications are rejected before any human contact, fit is not the variable being tested; something structural is (title mismatch, ATS filtering, work authorisation, overqualification). Say so plainly. More applications will not fix a structural filter.

## Honesty rules: these matter more than completeness

- **Never invent experience.** If a role needs a skill the user has not shown, ask. Don't infer hands-on experience from a degree or job title.
- If the user says an area is thin, **cut the claims** rather than softening them.
- Leave `⟨Confirm: …⟩` placeholders when a specific is needed, and list them in chat so nothing ships unverified.
- Flag work-authorisation, clearance and language gates early, before effort is spent.
- **Say when a match is weak, even if the user has already decided to apply.** Log it with the real score and tag it `job/stretch`. A 42% application chosen knowingly is fine; one recorded as a good fit corrupts the data.

## Writing the notes

Application notes are working documents, not reports. Concrete over comprehensive. If a section has nothing real in it, leave the stub rather than padding it. Company research carries facts with numbers (headcount, rating, process length, funding), not adjectives.
