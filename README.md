<p align="center"><img src="assets/icon.png" width="128" alt="Job Tracker icon"></p>

<h1 align="center">Job Tracker</h1>

<p align="center"><b>Logs, updates and reviews job applications in Obsidian and regenerates Tracker.md.</b></p>

<p align="center">A plugin for Claude and Claude Code · v1.0.1 · MIT · <a href="TEST_REPORT.md">tested 2026-12-18</a></p>

## What it does

A job-search record keeper built on an Obsidian vault. Each application is one note whose YAML frontmatter is the single source of truth; a Python script regenerates a plain-Markdown Tracker.md from it. The skill handles new applications (with company research and an honest match score), status changes, follow-up checks and a weekly review that diagnoses where the funnel breaks.

## Benefits

| Benefit | Why it matters |
|---|---|
| **One source of truth** | Frontmatter drives everything; the tracker is regenerated, never hand-edited, so it can't drift out of date. |
| **Diagnoses, not just counts** | A symptom table maps 'no responses / no interviews / no offers' to the real problem: CV targeting, networking, preparation or negotiation. |
| **Finds structural filters** | Comparing match score to outcome shows when rejections are not about fit (title mismatch, ATS, work authorisation). |
| **Never lose a follow-up** | Every application gets a follow-up date based on the company's real hiring-process length; overdue items are reported. |
| **Honest data** | Weak matches are logged with their real score and tagged job/stretch, so the statistics stay trustworthy. |
| **Works in plain Obsidian** | Tracker.md needs no plugins; a Dataview hub is optional. |
| **One clear next step** | The weekly review names the single highest-leverage change instead of a list of ten. |

## How it works

1. 'I applied for <job>': fetch posting, research company and process length, create the note with full frontmatter and match score, list ranked risks, regenerate
2. Status change: update status/closed, append a timeline row, record whether it died before or after a human, regenerate
3. 'What needs following up?': regenerate and report snapshot numbers plus overdue items; offer to draft follow-ups
4. Weekly review: sent this week, live count, interviews, referral ratio, overdue; diagnose and name one change

## How to use it

Ask in plain language, for example:

- "I applied for <role> at <company>"
- "<Company> rejected me"
- "Update my tracker"
- "What needs following up?"
- "Weekly review of my job search"

## Requirements

- An Obsidian vault with a Jobs/Applications/ folder connected to the session (the skill offers to create the structure)
- Web fetch for postings and company research
- Optional: Python 3 to run tools/build_tracker.py yourself

## Install

### Claude (claude.ai and desktop app)
1. Download [`job-tracker.plugin`](https://github.com/jaikushwaha7/job-tracker/raw/main/dist/job-tracker.plugin) or the skill alone, [`job-tracker-skill.zip`](https://github.com/jaikushwaha7/job-tracker/raw/main/dist/job-tracker-skill.zip).
2. Open **claude.ai/plugins**, select **Add › Upload plugin**, and choose the file.
3. Turn it on. Use it from **+ › Plugins**, the `/` menu, or just ask in plain language.

On Team and Enterprise plans, uploading depends on your organization's settings; an owner can make it available to everyone under **Organization settings › Library**.

### Claude Code
```
/plugin install job-tracker --marketplace jaikushwaha7/job-tracker
```
On older versions: `/plugin marketplace add jaikushwaha7/job-tracker`, then `/plugin install job-tracker@job-tracker`.


## Run the tracker without Claude

```bash
python3 tools/build_tracker.py "/path/to/Vault/Jobs"
python3 -m unittest discover -s tests      # 9 tests against sample data
```

## What's in this repository

| Path | Purpose |
|---|---|
| `plugin/` | The plugin: `.claude-plugin/plugin.json`, `skills/job-tracker/` (`SKILL.md` and its references), README, license, icon. This is the folder submitted to the Claude directory |
| `.claude-plugin/marketplace.json` | Lets Claude Code install it straight from this repo |
| `tools/build_tracker.py` | Standalone tracker script (same spec as the skill) |

| `assets/icon.*` | Icon |
| `docs/documentation.html` | Documentation page |
| `dist/` | Ready-to-upload packages |
| `tests/` | Unit tests and sample data |
| `TEST_REPORT.md` | Validation and test results |

## License

MIT © Jai Kushwaha
