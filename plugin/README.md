# Job Tracker

Logs, updates and reviews job applications in Obsidian and regenerates Tracker.md.

Version 1.0.1 · MIT · https://github.com/jaikushwaha7/job-tracker

## What it does

A job-search record keeper built on an Obsidian vault. Each application is one note whose YAML frontmatter is the single source of truth; a Python script regenerates a plain-Markdown Tracker.md from it. The skill handles new applications (with company research and an honest match score), status changes, follow-up checks and a weekly review that diagnoses where the funnel breaks.

## Benefits

- **One source of truth**: Frontmatter drives everything; the tracker is regenerated, never hand-edited, so it can't drift out of date.
- **Diagnoses, not just counts**: A symptom table maps 'no responses / no interviews / no offers' to the real problem: CV targeting, networking, preparation or negotiation.
- **Finds structural filters**: Comparing match score to outcome shows when rejections are not about fit (title mismatch, ATS, work authorisation).
- **Never lose a follow-up**: Every application gets a follow-up date based on the company's real hiring-process length; overdue items are reported.
- **Honest data**: Weak matches are logged with their real score and tagged job/stretch, so the statistics stay trustworthy.
- **Works in plain Obsidian**: Tracker.md needs no plugins; a Dataview hub is optional.
- **One clear next step**: The weekly review names the single highest-leverage change instead of a list of ten.

## How to use it

- I applied for <role> at <company>
- <Company> rejected me
- Update my tracker
- What needs following up?
- Weekly review of my job search

## Requirements

- An Obsidian vault with a Jobs/Applications/ folder connected to the session (the skill offers to create the structure)
- Web fetch for postings and company research
- Optional: Python 3 to run tools/build_tracker.py yourself

## Install (Claude Code)

```
/plugin install job-tracker --marketplace jaikushwaha7/job-tracker
```
