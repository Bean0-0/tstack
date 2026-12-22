# bstack

Bean's fork of [t3dotgg/tstack](https://github.com/t3dotgg/tstack).

The agent skills I use every day, cleaned up so anyone can use them. They work
in Claude Code and Codex. Some use [T3 Code](https://github.com/pingdotgg/t3code)
features when they are available and fall back to native tools when they are
not.

## Skills

| Skill | Say | What it does |
|---|---|---|
| `full-send` | "full send" | Takes a change to a merged PR with nobody watching: proves it, reviews it, files it, babysits it, merges it. |
| `full-stop` | "full stop" | Same as `full-send`, but stops when the PR is ready for you to merge. |
| `council` | "council" | Gets review from Claude Opus and GPT Sol, and loops until they agree. |
| `sol-loop` | "sol loop" | Reviews a change with GPT Sol in a loop until both agents agree. |
| `file-pr` | "file a PR" | Files a short PR that leads with the problem, not an inventory of changes. |
| `takeover` | "take over" | Finishes someone else's PR, branch, or agent thread, and keeps their credit. |
| `babysit-pr` | "babysit" | Watches a PR through CI and review bots, and fixes the real findings. |
| `modernize` | "modernize" | Rebases an old PR and decides if it should still exist. |
| `catch-up` | "catch up" | Summarizes where an old thread stands and recommends a next step. Read-only in this fork. |
| `leaving-pr-comments` | (automatic) | Formats comments that an agent posts on your behalf. |
| `grilling` | "grill me" | Questions a plan or idea until every decision is settled. From [mattpocock/skills](https://github.com/mattpocock/skills). |
| `blast-radius` | `/blast-radius` | Finds what a change could break elsewhere and proves the key safety fact. Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack). |

Some skills call others. Install the ones they need too:

- `full-send` uses `sol-loop`, `file-pr`, and `babysit-pr`.
- `full-stop` uses `full-send`.
- `takeover` uses `modernize`, `file-pr`, `babysit-pr`, and `leaving-pr-comments`.
- `file-pr`, `babysit-pr`, and `modernize` use `leaving-pr-comments`.

## Install

Clone the fork once on each computer and keep that checkout in place. The
installer links each skill into the global directories for Antigravity,
Claude Code, and Codex. It uses directory junctions on Windows and symbolic
links on macOS.

```bash
git clone https://github.com/Bean0-0/bstack.git
cd bstack
python3 scripts/install.py  # macOS
```

On Windows, run `python scripts/install.py` from the checkout. Open a fresh
agent session to discover the skills.

## Update and add skills

GitHub Actions merges `t3dotgg/tstack` into this fork daily. You can also run
**Sync upstream TStack** manually from the Actions tab. If a merge conflicts,
the run stops and leaves the fork's `main` branch at its previous commit.

To pick up updates, run `git pull --ff-only` in the checkout on each computer,
then rerun the installer. Existing skill links pick up edits as soon as the
checkout updates. Rerunning the installer adds newly available skills and
cleans up links to removed skills.

Add a personal skill at `custom-skills/<skill-name>/SKILL.md` with `name` and
`description` in its frontmatter. Keep any supporting files in the same folder.
Use a unique name across both skill directories. Commit and push the changes
to the fork, then pull and rerun the installer on the other computer.

## Requirements

- An authenticated [GitHub CLI](https://cli.github.com) (`gh`).
- Python 3 for the installer and `babysit-pr`'s `pr-wait` script.
- `council` and `sol-loop` need subagents on other providers' models. T3 Code
  does this with `delegate_task`. Otherwise you need a harness that can run
  those models.

## Make them yours

These are starting points. Edit them. Put personal settings, like which models
sit on your council, in your `CLAUDE.md` or `AGENTS.md`, so you can update the
skills without losing them.

## License

[MIT](LICENSE)
