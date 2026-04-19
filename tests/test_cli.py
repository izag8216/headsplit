"""Tests for CLI commands."""

import json

import pytest
from click.testing import CliRunner

from headsplit.cli import main


@pytest.fixture
def runner():
    return CliRunner()


class TestGenerateCommand:
    def test_generate_basic(self, runner):
        result = runner.invoke(main, ["generate", "--topic", "Python testing", "--count", "5"])
        assert result.exit_code == 0
        assert "Python testing" in result.output

    def test_generate_json_output(self, runner):
        result = runner.invoke(main, ["generate", "-t", "AI tools", "-n", "3", "-j"])
        assert result.exit_code == 0
        data = json.loads(result.output)
        assert isinstance(data, list)
        assert len(data) <= 3
        assert "headline" in data[0]

    def test_generate_with_framework(self, runner):
        result = runner.invoke(main, ["generate", "-t", "test", "-f", "aida", "-n", "3"])
        assert result.exit_code == 0
        assert "AIDA" in result.output

    def test_generate_min_score_filter(self, runner):
        result = runner.invoke(main, ["generate", "-t", "test", "-m", "9.0"])
        assert result.exit_code in (0, 1)

    def test_generate_missing_topic(self, runner):
        result = runner.invoke(main, ["generate"])
        assert result.exit_code != 0

    def test_generate_default_count(self, runner):
        result = runner.invoke(main, ["generate", "-t", "test"])
        assert result.exit_code == 0


class TestScoreCommand:
    def test_score_basic(self, runner):
        result = runner.invoke(main, ["score", "How to Build Better Software"])
        assert result.exit_code == 0
        assert "How to Build Better Software" in result.output
        assert "Composite" in result.output

    def test_score_json_output(self, runner):
        result = runner.invoke(main, ["score", "Test Headline", "-j"])
        assert result.exit_code == 0
        data = json.loads(result.output)
        assert "emotional" in data
        assert "composite" in data

    def test_score_with_framework(self, runner):
        result = runner.invoke(main, ["score", "How to Code Better", "-f", "howto"])
        assert result.exit_code == 0


class TestVersionCommand:
    def test_version(self, runner):
        result = runner.invoke(main, ["--version"])
        assert result.exit_code == 0
        assert "headsplit" in result.output


class TestHelpCommand:
    def test_help(self, runner):
        result = runner.invoke(main, ["--help"])
        assert result.exit_code == 0
        assert "headsplit" in result.output

    def test_generate_help(self, runner):
        result = runner.invoke(main, ["generate", "--help"])
        assert result.exit_code == 0
        assert "--topic" in result.output

    def test_score_help(self, runner):
        result = runner.invoke(main, ["score", "--help"])
        assert result.exit_code == 0
