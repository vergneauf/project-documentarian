"""Install one personal agent and its shared documentation skill."""
import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLIENTS = ("codex", "claude", "antigravity", "opencode")


def config_home(variable, fallback):
    return Path(os.environ.get(variable) or fallback).expanduser()


def install(client):
    home = Path.home()
    roots = {
        "codex": config_home("CODEX_HOME", home / ".codex"),
        "claude": config_home("CLAUDE_CONFIG_DIR", home / ".claude"),
        "antigravity": home / ".gemini/config",
        "opencode": config_home("XDG_CONFIG_HOME", home / ".config") / "opencode",
    }
    source = ROOT / "skills/project-docs/SKILL.md"
    shared = home / ".agents/skills/project-docs"
    name = "project_documentarian.toml" if client == "codex" else "project-documentarian.md"
    agent = roots[client] / "agents" / name
    files = [(source, shared / "SKILL.md"), (ROOT / "agents" / client / name, agent)]
    link = roots[client] / "skills/project-docs" if client in ("claude", "antigravity") else None

    for src, dst in files:
        if os.path.lexists(dst) and (not dst.is_file() or dst.read_bytes() != src.read_bytes()):
            raise ValueError(f"Existing file differs: {dst}. Review it before installing.")
    if link and os.path.lexists(link) and link.resolve() != shared.resolve():
        raise ValueError(f"Skill path already in use: {link}")

    for src, dst in files:
        if not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            with dst.open("xb") as out:
                out.write(src.read_bytes())
    if link and not link.exists():
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(shared, target_is_directory=True)
    print(f"Ready: {agent}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=CLIENTS)
    try:
        install(parser.parse_args().client)
    except (OSError, ValueError) as error:
        sys.exit(str(error))
