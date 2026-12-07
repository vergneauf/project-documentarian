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

## Try it on your project

You need Git, Python 3.8 or later and one of the four agent clients. These shell
commands target macOS and Linux. From the directory where you keep your tools:

```sh
git clone https://github.com/vergneauf/project-documentarian.git
cd project-documentarian
python3 install.py claude
```

Replace `claude` with `codex`, `antigravity` or `opencode` for another client.
The installer prints `Ready:` followed by the personal agent file it installed.
Open a fresh session in **the repository you want to document** and ask:

> Use project-documentarian to review the README quickstart for a first-time user.
> Run the example if possible. Report the first step that fails, the evidence
> and a correction. Keep this pass read-only.

In Codex, spell the role **`project_documentarian`**. For an editing pass, ask
the agent to apply the correction and run the revised example.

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
