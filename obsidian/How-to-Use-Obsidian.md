---
title: How to Use This Vault in Obsidian
tags: [ai-dev-brain, obsidian, how-to]
type: guide
updated: 2026-12-01
source: task brief 2026-12-01; repo README (kit setup); v1 README (Quickstart)
---

# How to Use This Vault in Obsidian

## Open it as a vault

This folder alone — `obsidian/` inside the `ai-dev-brain-v2` repo — **is** the vault. Plain Markdown, no plugins required, no Dataview.

- **Desktop:** Obsidian → Open folder as vault → pick the `obsidian/` folder.
- **Mobile:** Obsidian → Create new vault / Open folder as vault → pick the same `obsidian/` folder (via your sync method — e.g. clone/sync the repo folder onto the phone first; Obsidian itself does not clone git repos).
- Start at [[Home]] — it links to every other note. If Obsidian opens on another note, use the file explorer or search for `Home`.

## Navigate it

- **Graph View** (`Ctrl/Cmd + G`): see how the charter, house style, stack notes and projects connect. The most-linked notes are the load-bearing ones.
- **Search** (`Ctrl/Cmd + Shift + F`): search a package, error, or pattern across the whole brain — e.g. `RevenueCat`, `SecureStore`, `runtimeVersion`.
- **Backlinks** (right pane): open any note and see everything that references it — e.g. every note that links to [[Gotchas]].
- **Tags:** `#ai-dev-brain` on everything; project notes carry their stack tags; gotchas carry `#gotcha`. Click a tag to list all notes with it.
- **Wikilinks:** links between vault notes use `[[Note Name]]` (and `[[Projects/Rasoi]]` for project notes). Links to files *outside* the vault — the kit's skill files at `../skills/...` — are plain relative Markdown links; Obsidian cannot open them as vault notes. See [[Skills]] for the explanation.

## How Claude Code reads it

The vault is for **reading and thinking**. The executable kit is at the **repo root** — clone the repo and use the kit from there:

```bash
git clone https://github.com/Bhagirihi/ai-dev-brain-v2.git ~/dev/ai-dev-brain-v2
cp -r ~/dev/ai-dev-brain-v2/brain-template ~/dev/my-project/brain
bash ~/dev/ai-dev-brain-v2/integrations/setup.sh \
  --kit-path ~/dev/ai-dev-brain-v2 \
  --project ~/dev/my-project
```

`setup.sh` verifies the kit path, then writes `AGENTS.md` and `.cursor/rules/dev-brain.mdc` into the project with that real path substituted. Then start Claude Code in the project (`cd ~/dev/my-project && claude`) and tell it to follow `AGENTS.md` session start. The kit path is the **repo root**, not the vault — the vault is `repo/obsidian/`, for reading.

When you want Claude Code to use a vault note in a session, point it at the file — e.g. "Read `~/dev/ai-dev-brain-v2/obsidian/House-Style.md` and follow it for this project" — or paste the note into the session. Claude Code reads the repo files directly; Obsidian is the human-readable view of the same brain.

## How to update the vault

1. Edit a note in Obsidian (or any text editor). Keep the YAML frontmatter at the top (`title`, `tags`, `type`, `updated`, `source`) and update the `updated:` date.
2. Keep links as `[[Wikilinks]]` between vault notes. If you rename a note, Obsidian updates its links automatically — use Obsidian's rename, not a raw file rename.
3. Commit in git from the repo root, then `git pull` on any other machine to get the update. The vault and the kit travel together in the same repo.
4. After a project, do the v1 retro: what did the brain get wrong? Put it in that project's `brain/GOTCHAS.md`, and if it's universal, promote it to [[Gotchas]] here (and to the kit's `core/` in a later kit update).

## What this vault is not

- It is not the kit: it has no `setup.sh`, no executable QA gates, no skill files. Those live at the repo root.
- It is not a SaaS product and it is not "SOW in, product out" with zero human — see [[Senior-Charter]] for the authority line, including production deploys never going solo.

Related: [[Home]], [[Skills]], [[Senior-Charter]].
