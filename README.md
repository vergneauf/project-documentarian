# Project Documentarian

A documentation agent for **Codex, Claude Code, Antigravity and OpenCode**.
Give it a repository and a reader's task. It follows the implementation, tries
the documented steps and edits the README or guide. You can also ask for a
read-only review before opening a project to outside contributors.

For example, the [original line-tally README](examples/line-tally/before.md)
tells readers to install a global npm command. The [manifest](examples/line-tally/package.json)
marks the package private and declares no executable. The
[revised README](examples/line-tally/README.md) runs the script from source
and shows the expected count for an input containing blank lines.

## Try your first review

You need Git, Python 3.8 or later and one of the four agent clients. These shell
commands target macOS and Linux. Run them from the directory where you keep your tools.

```sh
git clone https://github.com/vergneauf/project-documentarian.git
cd project-documentarian
python3 install.py claude
```

Replace `claude` with `codex`, `antigravity` or `opencode` for another client.
The installer prints `Ready:` followed by the personal agent file it installed.
If you use a custom client profile, see the [installation guide](docs/installation.md).

To try a review with a known result, use Node.js 22 or later and run
`cd examples/line-tally` from the checkout. Start a fresh session in that directory.
Use the name **`project_documentarian`** for Codex or **`project-documentarian`**
for the other clients. Try this prompt in Claude Code.

> Use project-documentarian to review the setup in before.md for someone with a
> source checkout. Check it against package.json, run the example in README.md,
> and report the correction and observed output in chat.

The review should explain that the package is private and has no npm executable.
The local command `node tally.mjs checklist.txt` prints `2` for the file the example creates.

For your own project, start a fresh session in **the repository you want to
document**, name the guide and describe what its reader needs to do. For an
editing pass, ask the agent to apply the correction and run the revised example.

## What to ask for

| Reader's need | Example assignment |
| --- | --- |
| First successful use | Write a quickstart with one runnable example and its expected output. |
| Operating a feature | Document how to configure this feature. Trace each option to its parser and check the defaults. |
| Understanding the design | Explain how a request reaches storage. Link the entry point, implementation and relevant decision record. |
| Opening a repository | Review the public contents, license and contribution path. Draft the missing guides and identify decisions the maintainer still owns. |

The four [agent definitions](agents) use one [writing and review skill](skills/project-docs/SKILL.md).
The assistant works with the permissions of its host client. Its handoff should
identify what it actually checked and any steps that still need a maintainer.

[Installation and troubleshooting](docs/installation.md) · [Contributing and local checks](CONTRIBUTING.md)

## License

Project Documentarian is licensed under the [Apache License, Version 2.0](LICENSE).
