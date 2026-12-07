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
`CODEX_HOME` or `CLAUDE_CONFIG_DIR` as the client. OpenCode installs its role
under `$XDG_CONFIG_HOME/opencode/agents/` when `XDG_CONFIG_HOME` is set.
These settings change the role destination. The shared skill still lives under
`~/.agents/skills/project-docs/`.

## Verify discovery

Start a fresh session in the repository you want to document. With the Antigravity
CLI, run `agy agents`. With OpenCode, run `opencode agent list`. In Claude Code,
use `/agents`. Look for `project-documentarian`. In Codex, ask it to delegate
the README review to `project_documentarian`.

If the role is missing, compare the `Ready:` path printed at installation with
the active client's configuration directory. If the role loads but cannot read
its instructions, check that the client can open `~/.agents/skills/project-docs/SKILL.md`.

## Update or uninstall

Pull the version you want and rerun the installer for each client you use.
Identical files are accepted. If you see `Existing file differs`, compare the
reported file with its source under `agents/` or `skills/` in the checkout.
Move the installed file aside and rerun the installer when you are ready to use
the checkout's version. Changes to the shared skill affect every client that uses it.

If you see `Skill path already in use`, inspect the reported Claude Code or
Antigravity skill path. Move the conflicting link or directory to a backup
location, then rerun the installer to create the link to the shared skill.

To remove a client, delete its installed role file from the path printed at
installation. For Claude Code or Antigravity, also remove the
`skills/project-docs` symlink under that client's configuration directory.
Remove the shared skill only after the last client that uses it is uninstalled.
