# Contributing to headsplit

Thank you for your interest in contributing!

## Development Setup

```bash
# Clone the repository
git clone https://github.com/izag8216/headsplit.git
cd headsplit

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install with dev dependencies
pip install -e ".[dev]"
```

## Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=headsplit --cov-report=term-missing

# Coverage must stay above 80%
pytest tests/ --cov=headsplit --cov-fail-under=80
```

## Code Style

- Follow PEP 8
- Use type hints for all function signatures
- Keep functions under 50 lines
- Immutable dataclasses for data structures

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Write tests first (TDD)
4. Ensure all tests pass and coverage stays above 80%
5. Commit with conventional commit messages (`feat:`, `fix:`, `docs:`, `test:`)
6. Open a pull request

## Reporting Issues

- Use GitHub Issues
- Include Python version, OS, and steps to reproduce
- Include expected vs. actual behavior
