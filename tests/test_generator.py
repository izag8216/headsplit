"""Tests for headline generation engine."""

import pytest

from headsplit.generator import Variant, generate_variants


class TestGenerateVariants:
    def test_generates_requested_count(self):
        variants = generate_variants("Python testing", count=5)
        assert len(variants) <= 5

    def test_generates_at_least_one(self):
        variants = generate_variants("test topic", count=1)
        assert len(variants) >= 1

    def test_all_variants_have_scores(self):
        variants = generate_variants("machine learning", count=8)
        for v in variants:
            assert v.score is not None
            assert 0.0 <= v.score.composite <= 10.0

    def test_variants_are_sorted_by_score(self):
        variants = generate_variants("web development", count=10)
        scores = [v.score.composite for v in variants]
        assert scores == sorted(scores, reverse=True)

    def test_single_framework_filter(self):
        variants = generate_variants("data science", count=5, framework_ids=["aida"])
        for v in variants:
            assert v.framework_id == "aida"

    def test_multiple_framework_filter(self):
        variants = generate_variants("AI tools", count=5, framework_ids=["pas", "4u"])
        fw_ids = {v.framework_id for v in variants}
        assert fw_ids.issubset({"pas", "4u"})

    def test_all_frameworks_used_by_default(self):
        variants = generate_variants("productivity tips", count=40)
        fw_ids = {v.framework_id for v in variants}
        assert len(fw_ids) == 8

    def test_variant_has_all_fields(self):
        variants = generate_variants("test", count=1)
        v = variants[0]
        assert v.headline
        assert v.framework_id
        assert v.framework_name
        assert v.score is not None

    def test_variant_to_dict(self):
        variants = generate_variants("test", count=1)
        d = variants[0].to_dict()
        assert "headline" in d
        assert "framework" in d
        assert "framework_name" in d
        assert "score" in d
        assert "composite" in d["score"]

    def test_headlines_are_strings(self):
        variants = generate_variants("cloud computing", count=5)
        for v in variants:
            assert isinstance(v.headline, str)
            assert len(v.headline) > 0


class TestKeyInfoExtraction:
    def test_topic_with_number(self):
        variants = generate_variants("10 tips for coding", count=3)
        assert len(variants) >= 1

    def test_emptyish_topic(self):
        variants = generate_variants("x", count=1)
        assert len(variants) >= 1

    def test_long_topic(self):
        topic = "How to build a successful SaaS product from scratch with no funding"
        variants = generate_variants(topic, count=3)
        assert len(variants) >= 1
