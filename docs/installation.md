# Install and maintain the personal agent

From the checkout, run `python3 install.py CLIENT` once for each client you use.
All four read the writing instructions from `~/.agents/skills/project-docs/SKILL.md`.
Claude Code and Antigravity also receive a directory symlink in their own skill
registries. Installation copies the definitions, so the checkout can move afterward.

| Client argument | Default role file under your home directory | Role name in a prompt |
| --- | --- | --- |
| `codex` | `.codex/agents/project_documentarian.toml` | `project_documentarian` |
| `claude` | `.claude/agents/project-documentarian.md` | `project-documentarian` |
| `antigravity` | `.gemini/config/agents/project-documentarian.md` | `project-documentarian` |
| `opencode` | `.config/opencode/agents/project-documentarian.md` | `project-documentarian` |

For a separate Codex or Claude profile, run the installer with the same
`CODEX_HOME` or `CLAUDE_CONFIG_DIR` as the client. The OpenCode destination
honors `XDG_CONFIG_HOME`. Check the path printed by the installer.

## Verify discovery

Start a fresh session in another directory. Check the available agents in your
client. With the Antigravity CLI, run `agy agents`. With OpenCode, run
`opencode agent list`. In Claude Code, use `/agents`. In Codex, ask it to
delegate the README review to `project_documentarian`. The client needs read
access to the shared skill and to the target repository.

## Update or uninstall

Pull the version you want and rerun the installer. Identical files are accepted.
If an existing file differs, compare the installed copy with the checkout before
replacing it. Move aside a customized copy you want to keep, then rerun the
installer. Changes to the shared skill affect every client that uses it.

To remove a client, delete its installed role file from the path printed at
installation. For Claude Code or Antigravity, also remove the
`skills/project-docs` symlink under that client's configuration directory.
Remove the shared skill only after the last client that uses it is uninstalled.
