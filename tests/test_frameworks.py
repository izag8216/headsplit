"""Tests for framework definitions."""

import pytest

from headsplit.frameworks import FRAMEWORKS, Framework, get_all_frameworks, get_framework


class TestFrameworks:
    def test_all_frameworks_exist(self):
        expected = {"aida", "pas", "4u", "bab", "fab", "question", "howto", "curiosity"}
        assert set(FRAMEWORKS.keys()) == expected

    def test_get_framework_valid(self):
        fw = get_framework("aida")
        assert fw.id == "aida"
        assert fw.name == "AIDA"
        assert isinstance(fw, Framework)

    def test_get_framework_invalid(self):
        with pytest.raises(ValueError, match="Unknown framework"):
            get_framework("nonexistent")

    def test_get_all_frameworks_count(self):
        fws = get_all_frameworks()
        assert len(fws) == 8

    def test_framework_has_all_fields(self):
        for fw in get_all_frameworks():
            assert fw.id
            assert fw.name
            assert fw.description
            assert fw.template
            assert fw.example

    def test_framework_is_frozen(self):
        fw = get_framework("aida")
        with pytest.raises(AttributeError):
            fw.id = "changed"

    def test_4u_framework_id(self):
        fw = get_framework("4u")
        assert fw.name == "4U"
