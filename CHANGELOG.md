# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/).

## [1.0.0] - 2025-04-19

### Added

- `generate` command: produce scored headline variants across 8 copywriting frameworks
- `score` command: evaluate existing headlines on 4 dimensions
- `interactive` command: browse, regenerate, and inspect variants interactively
- 8 copywriting frameworks: AIDA, PAS, 4U, BAB, FAB, Question, How-To, Curiosity Gap
- 4-dimension scoring: Emotional Impact, Clarity, Length, Framework Adherence
- JSON output mode for all commands (`--json-output`)
- Framework filtering (`--framework`)
- Minimum score filtering (`--min-score`)
- Source file input for interactive mode (`--source`)
- Custom SVG header design
- Full test suite (50 tests, 90% coverage)
- CI workflow (Python 3.10/3.11/3.12)
- i18n: English + Japanese README
