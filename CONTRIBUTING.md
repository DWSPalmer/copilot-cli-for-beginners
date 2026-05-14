## Contributing

[fork]: https://github.com/github/REPO/fork
[pr]: https://github.com/github/REPO/compare

Hi there! We're thrilled that you'd like to contribute to this project. Your help is essential for keeping it great.

Contributions to this project are [released](https://help.github.com/articles/github-terms-of-service/#6-contributions-under-repository-license) to the public under the [project's open source license](LICENSE.txt).

Please note that this project is released with a [Contributor Code of Conduct](CODE_OF_CONDUCT.md). By participating in this project you agree to abide by its terms.

## Contributor Quickstart

1. Fork this repository and clone your fork.
2. Create a feature branch for your change.
3. Run local validation before opening a pull request.

Recommended local checks from repo root:

```bash
bash scripts/run-ci-baseline.sh
```

For coverage evidence on Walk exercises:

```bash
bash scripts/run-coverage.sh
```

## Branch Naming for Track Exercises

Use track-aware branch names:

- `crawl/<github-id>/exN-<topic>`
- `walk/<github-id>/exN-<topic>`
- `run/<github-id>/exN-<topic>`

## Pull Request Expectations

Each PR should include:

1. Scope summary (what changed and why)
2. Verification evidence (commands + key output)
3. Review focus (where reviewers should concentrate)
4. Risk and rollback notes (revert target commit SHA)

Suggested PR sections:

1. Summary
2. Review focus
3. Evidence
4. Risk and rollback

Copilot drafting prompt:

```text
Draft a PR description with sections: Summary, Review focus, Evidence, Risk and rollback.
Use concise bullets and include exact validation commands and key output lines.
```

## Copilot Onboarding Prompt

Use this prompt to onboard quickly when starting work in this repo:

```text
Read README.md, CONTRIBUTING.md, and ai-track-docs/coverage.md.
Summarize repository structure, test/validation commands, and PR expectations.
Propose the smallest safe plan for my next branch task, including verification commands.
```
