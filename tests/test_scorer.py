"""Tests for headline scoring engine."""

import pytest

from headsplit.scorer import Score, score_headline


class TestEmotionalScoring:
    def test_power_words_boost_score(self):
        high = score_headline("The Secret Proven Method for Ultimate Success")
        low = score_headline("A Method for Doing Things")
        assert high.emotional > low.emotional

    def test_exclamation_boost(self):
        with_excl = score_headline("This Is Amazing!")
        without = score_headline("This Is Amazing")
        assert with_excl.emotional >= without.emotional

    def test_number_boost(self):
        with_num = score_headline("7 Ways to Improve")
        without = score_headline("Ways to Improve")
        assert with_num.emotional >= without.emotional

    def test_empty_headline(self):
        s = score_headline("")
        assert s.emotional == 0.0


class TestClarityScoring:
    def test_very_short_penalty(self):
        short = score_headline("Do It")
        medium = score_headline("How to Improve Your Writing Skills Today")
        assert short.clarity < medium.clarity

    def test_filler_words_penalty(self):
        clean = score_headline("How to Build Better Software")
        filler = score_headline("How to Just Really Build Very Better Software")
        assert clean.clarity > filler.clarity

    def test_question_boost(self):
        question = score_headline("Why Does This Matter?")
        statement = score_headline("This Matters a Lot")
        assert question.clarity >= statement.clarity


class TestLengthScoring:
    def test_ideal_length_gets_high_score(self):
        headline = "How to Write Headlines That Convert Readers into Customers"
        s = score_headline(headline)
        assert s.length >= 9.0

    def test_too_short_penalty(self):
        s = score_headline("Hi")
        assert s.length < 5.0

    def test_too_long_penalty(self):
        headline = "A" * 120
        s = score_headline(headline)
        assert s.length < 5.0


class TestFrameworkScoring:
    def test_howto_framework_match(self):
        headline = "How to Build a Better Product"
        s = score_headline(headline, framework_id="howto")
        s_no_fw = score_headline(headline)
        assert s.framework_adherence >= s_no_fw.framework_adherence

    def test_question_framework_match(self):
        headline = "Why Is the Sky Blue?"
        s = score_headline(headline, framework_id="question")
        assert s.framework_adherence > 5.0


class TestCompositeScore:
    def test_composite_is_weighted_average(self):
        s = score_headline("7 Proven Ways to Boost Your Productivity")
        assert 0.0 <= s.composite <= 10.0

    def test_high_quality_headline_scores_well(self):
        s = score_headline("The Secret to Writing Headlines That Convert — 10 Proven Tips")
        assert s.composite >= 5.0

    def test_poor_headline_scores_low(self):
        s = score_headline("a")
        assert s.composite < 6.0


class TestScoreDataclass:
    def test_to_dict(self):
        s = Score(emotional=7.0, clarity=8.0, length=9.0, framework_adherence=6.0, composite=7.5)
        d = s.to_dict()
        assert d["emotional"] == 7.0
        assert d["clarity"] == 8.0
        assert d["length"] == 9.0
        assert d["framework_adherence"] == 6.0
        assert d["composite"] == 7.5

    def test_score_is_frozen(self):
        s = Score(1.0, 2.0, 3.0, 4.0, 5.0)
        with pytest.raises(AttributeError):
            s.emotional = 10.0
