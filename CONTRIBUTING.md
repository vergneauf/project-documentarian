# Contributing

For a documentation error, open an issue with the client, the step you tried,
the expected result and the result you observed. Redact private paths and
credentials. For a change, fork this repository, create a branch and open a
pull request against `main`.

Edit `skills/project-docs/SKILL.md` to change how all clients research, write
or review documentation. Edit an adapter under `agents/` for a client-specific
change. If an installation path changes, update the installer and its guide.

Run the installation checks from the repository root with Python 3.8 or later:

```sh
python3 -m unittest discover -s tests
```

For changes to the example, use Node.js 22 or later. Run the commands in the
[line-tally quickstart](examples/line-tally/README.md) from its directory and
confirm that the count is `2`. For changes to an adapter, also start the affected
client in a fresh session and check that it can load the agent. Mention the
client version and checks performed in the pull request.
