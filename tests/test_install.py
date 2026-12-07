from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InstallTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.env = {"HOME": temp.name, "CODEX_HOME": str(self.home / "codex-profile"),
                    "CLAUDE_CONFIG_DIR": str(self.home / "claude-profile"),
                    "XDG_CONFIG_HOME": str(self.home / "config")}

    def run_install(self, client):
        return subprocess.run([sys.executable, str(ROOT / "install.py"), client],
                              env=self.env, capture_output=True, text=True)

    def test_all_clients_share_the_skill_and_accept_a_repeat_install(self):
        roots = {"codex": "codex-profile", "claude": "claude-profile",
                 "antigravity": ".gemini/config", "opencode": "config/opencode"}
        shared = self.home / ".agents/skills/project-docs/SKILL.md"
        for client, folder in roots.items():
            with self.subTest(client=client):
                for _ in range(2):
                    result = self.run_install(client)
                    self.assertEqual(result.returncode, 0, result.stderr)
                source, = (ROOT / "agents" / client).iterdir()
                self.assertEqual((self.home / folder / "agents" / source.name).read_bytes(),
                                 source.read_bytes())
                if client in ("claude", "antigravity"):
                    self.assertTrue((self.home / folder / "skills/project-docs/SKILL.md").samefile(shared))
        self.assertEqual(shared.read_bytes(), (ROOT / "skills/project-docs/SKILL.md").read_bytes())

    def test_conflict_preserves_existing_role(self):
        role = self.home / "codex-profile/agents/project_documentarian.toml"
        role.parent.mkdir(parents=True)
        role.write_text("custom")
        self.assertNotEqual(self.run_install("codex").returncode, 0)
        self.assertEqual(role.read_text(), "custom")
        self.assertFalse((self.home / ".agents").exists())
