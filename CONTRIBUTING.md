# Contributing to Markdown Link Checker

Thank you for your interest in contributing to Markdown Link Checker.

This project is community-friendly, but it is currently **primarily maintained by a single maintainer**. That means reviews, roadmap decisions, and release timing are still personally curated by the project owner.

## Project Maintenance Status

- Current status: active but personally maintained
- Community contributions are welcome
- Small, focused, high-signal pull requests are preferred
- Large refactors or roadmap-changing proposals should be discussed in an Issue first

## How to Report a Bug

Please open a GitHub Issue and include the following information:

- A clear title describing the problem
- Your operating system and Python version
- The exact command you ran
- Expected behavior
- Actual behavior
- Error output or traceback, if any
- A minimal Markdown sample that reproduces the issue

Recommended issue title format:

```text
[bug] short summary of the problem
```

## Local Development Setup

```bash
git clone https://github.com/PerryLink/markdown-link-checker.git
cd markdown-link-checker
poetry install
poetry run pytest
```

Optional quality checks:

```bash
poetry run black src tests
poetry run ruff check src tests
```

## Code Style Guidelines

Please follow these rules before opening a Pull Request:

- Follow PEP 8
- Keep the code simple and focused
- Add or update tests when behavior changes
- Make sure all tests pass locally
- Avoid unrelated refactors in feature or bug-fix PRs

## Pull Request Process

1. Fork the repository
2. Create a focused feature branch
3. Make your change in small, reviewable commits
4. Add or update tests as needed
5. Run the local test suite
6. Open a Pull Request with a clear summary

A good Pull Request should include:

- What changed
- Why it changed
- How it was tested
- Any known limitations

Recommended PR title format:

```text
[type] short summary
```

Examples:

```text
[fix] handle timeout errors in batch checking
[feat] add recursive markdown scanning
[test] improve CLI coverage for empty directories
```

## Before You Submit

Please make sure:

- The change is directly related to the project scope
- The code follows PEP 8
- Tests pass
- Documentation is updated if behavior changed

## Communication

Be respectful, specific, and constructive. If you want to propose a major feature, please open an Issue first so we can align on scope before implementation.

## Final Call to Action

If you find this project helpful, please give it a ⭐️ Star!
