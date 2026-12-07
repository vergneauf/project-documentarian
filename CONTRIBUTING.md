# Contributing

For a documentation error, open an issue with the client, the step you tried,
the expected result and the result you observed. Redact private paths and
credentials. For a change, fork this repository, create a branch and open a
pull request against `main`. [GitHub issues](https://github.com/vergneauf/project-documentarian/issues)
· [Pull requests](https://github.com/vergneauf/project-documentarian/pulls)

Edit `skills/project-docs/SKILL.md` to change how all clients research, write
or review documentation. Edit an adapter under `agents/` for a client-specific
change. If an installation path changes, update the installer and its guide.

Run the installation checks from the repository root with Python 3.8 or later.
The tests use temporary profiles for all four clients.

```sh
python3 -m unittest discover -s tests
```

For changes to the example, use Node.js 22 or later. From the repository root,
run `cd examples/line-tally` and follow the quickstart. The count should be `2`.
[Example instructions](examples/line-tally/README.md)

For changes to an adapter or the shared skill, install your edited copy before
starting a fresh client session. Review any existing-file conflict and verify
that the client discovers the role. Include the client version, checks performed
and observed result in the pull request. [Installation and discovery](docs/installation.md)
