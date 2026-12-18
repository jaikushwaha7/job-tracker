# Tracker.md specification

`Tracker.md` is generated from the frontmatter of `Jobs/Applications/*.md`. Compute every number in code, then write the file in one go. Never hand-edit it.

## Input

- Include only notes whose frontmatter has `type: application`.
- `status` defaults to `saved` when empty. Valid values: `saved`, `applied`, `recruiter-screen`, `hiring-manager`, `technical`, `final`, `offer`, `rejected`, `withdrawn`.
- `applied`, `follow_up`, `closed` are `YYYY-MM-DD` dates (accept quoted dates too).
- `match` is an integer 0–100. A value like `"65%"` still counts as 65 but is listed under *Frontmatter problems*.
- `track` defaults to `unspecified`; `referral` is true only when literally `true`.

## Status groups

| Group | Statuses |
|---|---|
| Submitted | applied, recruiter-screen, hiring-manager, technical, final, offer, rejected, withdrawn |
| Live | applied, recruiter-screen, hiring-manager, technical, final |
| Reached a human | recruiter-screen, hiring-manager, technical, final, offer (or `reached_human: true`) |
| Interviews | hiring-manager, technical, final, offer |

## Sections, in this order

1. **Header:** `# Job search tracker`, then a quote line: `Generated <today> from Applications/ frontmatter. Do not edit by hand.`
2. **Snapshot:** one table row with Submitted · Live · Reached a human (count and % of submitted) · Interviews (count and %) · Offers · Rejected · Referral ratio (% of submitted with `referral: true`) · Sent this week (submitted with `applied` in the last 7 days).
3. **Flags** (bullets, or "None"):
   - **No interviews after N submissions** when N ≥ 5 and interviews = 0
   - **Referral ratio X%** when it is under 30%
   - **Every submitted '<track>' application was rejected** when a track has ≥ 3 submitted, all rejected or withdrawn, at least one rejected
4. **Overdue follow-ups:** Live applications with `follow_up` before today, oldest first: Company · Role · Follow-up due · Days overdue · Status.
5. **Match score vs outcome:** one row per band 85–100, 70–84, 50–69, 0–49 with Submitted · % reached a human · % rejected before a human.
6. **By track:** Total · Submitted · Live · Interviews · Rejected per track.
7. **By status:** count per status that occurs.
8. **All applications:** newest `applied` first: Company · Role · Status · Match · Applied · Follow-up · Track · Referral. Link the company as `[[Applications/<file name>\|<company>]]`.
9. **Frontmatter problems** (only when there are any): unknown status, non-date dates, `%` in match, missing match.

Percentages are rounded to whole numbers; show `–` when dividing by zero.

## Summary line to report

`Tracker.md: <n> applications, <s> submitted, <l> live, <i> interviews, <o> overdue follow-ups, <f> flags` (add `, <p> frontmatter problems` when any).
