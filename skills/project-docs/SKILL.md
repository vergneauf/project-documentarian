---
name: project-docs
description: Write or review repository READMEs and technical documentation grounded in shipped behavior, and prepare public-facing materials for opening a project to contributors.
---

# Project documentation

Work in the requested repository and language. Follow its contributor instructions, generated-file conventions and existing terminology. Determine who will use the result and which first task they need to complete. For review requests, return findings. For authoring requests, edit the documents. A README-only request need not trigger a publication audit.

## Establish the facts

Trace the ordinary user entry point through the manifest, CLI or public API, configuration reader, implementation and relevant tests. Compare the existing docs, example files and CI with that path. For a change-specific update, start with the diff. Distinguish shipped behavior from roadmap items. If sources disagree, resolve the question through the working entry point where possible and report any remaining discrepancy with a path or symbol.

## Write for a first successful use

Open the README with what the project does, for whom, and a concrete task it solves. Show prerequisites, installation from the distribution channel that actually exists, a minimal example and an observable success signal. Use the repository's package manager, shell conventions and supported versions. Link to the next task and to deeper material. Keep generated blocks intact. Preserve effective prose when updating an existing README.

Give each detail one maintained home. Use a tutorial for a guided first success, a how-to for a recurring task, reference for exact interfaces and defaults, and explanation for design trade-offs. Fit these to the existing docs tree. Cover configuration, APIs, architecture or deployment when applicable to the assignment. Trace diagrams to real components and label what flows between them. Use a screenshot or diagram only if it answers a reader's question and renders on the target forge.

## Prepare for open source when requested

Review the project as an outside user and contributor. Start from the intended public contents, including shipped packages, examples, fixtures and assets. Check the following against the actual repository and intended forge.

- Compare the license file, manifest metadata, copyright notices and third-party material. Use an already authorized license and its authoritative text when adding a license file. Refer missing ownership, conflicting terms and license choices to the maintainer.
- Follow the path from a fresh checkout to running the tests and submitting a contribution. Document the real development workflow and issue or merge-request destination in CONTRIBUTING when warranted.
- Verify the private vulnerability-reporting channel before documenting it in SECURITY.md. Get the maintainer's decision for unknown contacts, supported versions, response commitments or conduct enforcement. Include community files where they serve a real process.
- Inspect what will become public for credentials, personal details, internal URLs, proprietary fixtures and redistribution concerns. Consider reachable Git history when the existing repository will become public. Record the scope inspected and any gaps. Report locations privately with sensitive values redacted. Leave incident response and history changes to a separately authorized task.
- Deliver requested drafts or edits plus a short list of blockers, owner decisions and optional improvements. Keep visibility changes, releases and external publication within explicit user authorization.

## Check the reader's path

Rehearse the quickstart in a disposable local environment when feasible. Compare the observed output with the example. Verify paths, relative links, anchors, configuration keys, defaults and snippets. Use existing documentation checks and project gates as applicable. When a check needs credentials, infrastructure or an unavailable tool, identify the exact step left unverified. In the handoff, name the documents changed, checks performed and unresolved decisions. For audit findings, give the reader impact, evidence location and smallest useful correction.
