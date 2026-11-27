# Exporting your AI session history

Put your history in `prompts/`, as complete as your tool gives it. Several
sessions are fine: one file per session, named so the order is
clear, for example `prompts/01-plan.txt`, `prompts/02-backend.md`.

Before you commit it, read it once: you may replace secrets or personal
details with `[REDACTED]`. Do not remove or add turns.

**A file is required.** A share link alone is not enough: links can expire
or change, and our review reads only the files in `prompts/`. You may add
links as well, in `prompts/LINKS.md`. If your tool's only export is a share
link, use the copied-transcript fallback at the end.

Steps below are from each vendor's own documentation, read on 26 November
2026. "Not known" means we could not confirm the step from the vendor's
docs; use the fallback at the end.

## Claude Code

| Step | Source |
|---|---|
| In the session, run `/export prompts/<name>.txt` (for example `/export prompts/01-plan.txt`). Claude Code writes the whole conversation to that file as plain text. Use a new name for each export: an existing file may be overwritten without asking | [Sessions](https://code.claude.com/docs/en/sessions), [Commands](https://code.claude.com/docs/en/commands); run by us on 26 Nov 2026 |
| Or run `/export` alone and choose **Save to file**: the file is saved in the folder you started Claude Code in, so move it into `prompts/` | Same |
| A finished session can be reopened with `claude --resume` (or `/resume` inside Claude Code) and then exported the same way | [Sessions](https://code.claude.com/docs/en/sessions); run by us on 26 Nov 2026 |
| Do not commit the raw transcript files under `~/.claude/projects/`: besides the conversation they hold your own settings, instructions and account details. The `/export` file is what we need | [Sessions](https://code.claude.com/docs/en/sessions); checked by us on 26 Nov 2026 |

## Cursor

| Step | Source |
|---|---|
| Export a chat to a file | Not known: Cursor's page documents share links only |
| Share links (optional extra, not a substitute for a file): on Teams and Enterprise plans only, not on Individual or Pro, and not with the "No Storage" privacy mode | [Export and share](https://cursor.com/docs/agent/chat/export) |

Use the copied-transcript fallback below: copy every turn of each chat, in
order, into a file in `prompts/`.

## OpenAI Codex CLI

| Step | Source |
|---|---|
| In the session, type `/export` and choose **Save to file** (or **Copy to clipboard** and paste into a file in `prompts/`). Codex exports the complete conversation as Markdown. To save straight to a file, run `/export prompts/<name>.md`. Wait for the current turn to finish first | [Codex CLI commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli) |
| Reopen a past session with `codex resume` (by id, or the most recent), then `/export` it | [Codex CLI commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli) |
| Where session files are kept on disk | Not known: the page does not name a path |

## GitHub Copilot Chat (VS Code)

| Step | Source |
|---|---|
| Open the session in the Chat view, open the Command Palette, run **Chat: Export Chat...** and save the JSON file into `prompts/` | [Session history](https://code.visualstudio.com/docs/agents/run/sessions/session-history) |
| As Markdown instead: right-click in the chat and choose **Copy All**, then paste into a file in `prompts/` | [Session history](https://code.visualstudio.com/docs/agents/run/sessions/session-history) |
| Copilot Chat in JetBrains IDEs: export | Not known |

## ChatGPT and Claude.ai

Both document share links, not a file export of one chat
([ChatGPT shared links FAQ](https://help.openai.com/en/articles/7925741-chatgpt-shared-links-faq),
[Claude sharing and unsharing chats](https://support.claude.com/en/articles/10593882-sharing-and-unsharing-chats)).
A share link alone is not enough, so use the copied-transcript fallback
below. You may add the share link in `prompts/LINKS.md` as well.

## Fallback: a copied transcript

A tool's own file export is preferred: it scores higher than a copied
transcript. Use this only if your tool has no file export.

If your tool has no file export, copy the
whole conversation into a text or Markdown file in `prompts/`: every turn,
yours and the tool's, in order, with timestamps if the tool shows them. Say
in `NOTES.md` which tool you used and that this is a copy.

Screenshots alone are not enough.

## Parts you wrote by hand

No session is needed for them. Say which parts in `NOTES.md`.
