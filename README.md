[![header](docs/header.svg)](https://github.com/izag8216/headsplit)

<div align="center">

[![Python 3.10%2B](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MIT License](https://img.shields.io/badge/License-MIT-3DA639?style=for-the-badge)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-50%20passing-2EA44F?style=for-the-badge)](tests/)
[![Coverage](https://img.shields.io/badge/Coverage-90%25-brightgreen?style=for-the-badge)]()

**Headline & Title A/B Variant Generator**

Generate scored headline variants across 8 copywriting frameworks.

[English](#features) | [日本語](docs/README_ja.md)

</div>

---

## Features

- **8 Copywriting Frameworks** — AIDA, PAS, 4U, BAB, FAB, Question, How-To, Curiosity Gap
- **4-Dimension Scoring** — Emotional Impact, Clarity, Length Optimization, Framework Adherence
- **3 Commands** — `generate`, `score`, `interactive`
- **Offline First** — No API keys, no network calls, runs entirely locally
- **JSON Output** — Pipe into your workflow with `--json-output`

## Installation

```bash
pip install headsplit
```

## Usage

### Generate Headline Variants

```bash
# Generate 10 variants for a topic
headsplit generate --topic "Why I quit my job" --count 10

# Filter by specific framework(s)
headsplit generate -t "Productivity tips" -f aida -f pas -n 15

# JSON output for piping
headsplit generate -t "AI tools" -j

# Only show variants scoring above 7.0
headsplit generate -t "Remote work" --min-score 7.0
```

### Score an Existing Headline

```bash
# Score any headline
headsplit score "10 Tips for Better Code"

# Score against a specific framework
headsplit score "How to Build Better Software" -f howto

# JSON output
headsplit score "Your headline here" -j
```

### Interactive Mode

```bash
# Interactive browsing and regeneration
headsplit interactive

# Use first line of a markdown file as topic
headsplit interactive --source article.md
```

## Scoring Dimensions

| Dimension | Weight | Measures |
|-----------|--------|----------|
| Emotional Impact | 30% | Power words, urgency markers, number usage |
| Clarity | 25% | Word count optimization, filler word penalty, question detection |
| Length Optimization | 20% | Ideal range 30-65 characters |
| Framework Adherence | 25% | Pattern matching against framework templates |

## Frameworks

| Framework | Strategy |
|-----------|----------|
| **AIDA** | Attention -> Interest -> Desire -> Action |
| **PAS** | Problem -> Agitate -> Solution |
| **4U** | Useful, Urgent, Unique, Ultra-specific |
| **BAB** | Before -> After -> Bridge |
| **FAB** | Feature -> Advantage -> Benefit |
| **Question** | Engaging question that creates curiosity |
| **How-To** | Direct instructional promise |
| **Curiosity Gap** | Open a knowledge gap the reader must close |

## Development

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=headsplit --cov-report=term-missing
```

## License

[MIT](LICENSE) - fuku
