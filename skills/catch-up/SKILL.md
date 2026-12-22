---
name: catch-up
description: Trigger this if the user says 'catch up' or 'catch me up'.
---

# Catch Up

Get the user back into flow on an old thread with minimal cognitive load.

This is read-only. Do not edit files, commit, rebase, push, comment, close or
merge anything, stop processes, or settle the thread. `git fetch` is fine.
Recommend those actions instead and wait for the user to ask.

## Check where things stand

Read the thread, then verify against live GitHub and the latest default branch
rather than trusting what the thread last said:

- Was our PR merged or closed? If open, what are its CI and review states?
- Does the problem still exist, or was it fixed, removed, or made obsolete?
- Is someone else already further along?
- Has the base branch changed in a way the implementation no longer fits, even
  if it would rebase cleanly?
- Is there uncommitted or unpushed work?

## Summarize

Use plain English the user can scan in 15 seconds, with no commit log or diff
play-by-play:

- **What this is:** one sentence on the problem and why it still matters.
- **Where it's at:** PR/issue link, what's built, and live CI/review state.
- **What's left:** 1-3 bullets on actual blockers or remaining work.
- **Next step:** one recommended action: continue, rebase, rework, or drop. For
  drop, give the evidence and list what would need closing or cleaning up.

Say what you could not verify.
