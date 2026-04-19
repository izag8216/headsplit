"""Headline scoring engine — evaluates headlines on 4 dimensions."""

from dataclasses import dataclass

POWER_WORDS = frozenset({
    "secret", "proven", "ultimate", "essential", "critical", "breakthrough",
    "surprising", "remarkable", "powerful", "incredible", "exclusive", "urgent",
    "free", "new", "now", "instantly", "discover", "revealed", "hidden",
    "mistake", "warning", "dangerous", "deadly", "failure", "wrong", "never",
    "always", "hack", "trick", "truth", "lies", "myth", "science", "data",
    "research", "study", "guaranteed", "simple", "easy", "fast", "quick",
    "master", "dominate", "crush", "destroy", "explode", "skyrocket",
    "transform", "revolutionary", "game-changer", "unbelievable", "shocking",
})

QUESTION_STARTERS = frozenset({"who", "what", "where", "when", "why", "how", "do", "does", "is", "are", "can", "will", "would", "should", "could"})

IDEAL_LENGTH_RANGE = (30, 65)
EMOTIONAL_MULTIPLIER = 1.5
CLARITY_MULTIPLIER = 1.2
LENGTH_MULTIPLIER = 1.0
FRAMEWORK_MULTIPLIER = 1.3


@dataclass(frozen=True)
class Score:
    emotional: float
    clarity: float
    length: float
    framework_adherence: float
    composite: float

    def to_dict(self) -> dict[str, float]:
        return {
            "emotional": round(self.emotional, 1),
            "clarity": round(self.clarity, 1),
            "length": round(self.length, 1),
            "framework_adherence": round(self.framework_adherence, 1),
            "composite": round(self.composite, 1),
        }


def _score_emotional(headline: str) -> float:
    words = headline.lower().split()
    if not words:
        return 0.0
    power_count = sum(1 for w in words if w.strip(".,!?;:'\"") in POWER_WORDS)
    ratio = power_count / len(words)
    base = min(ratio * 10 * EMOTIONAL_MULTIPLIER, 10.0)
    has_exclamation = "!" in headline
    has_number = any(c.isdigit() for c in headline)
    bonus = 0.5 * has_exclamation + 0.3 * has_number
    return min(base + bonus, 10.0)


def _score_clarity(headline: str) -> float:
    words = headline.split()
    if not words:
        return 0.0
    score = 7.0
    if len(words) <= 4:
        score -= 1.5
    if len(words) >= 18:
        score -= 2.0
    filler_words = {"very", "really", "just", "actually", "basically", "literally"}
    filler_count = sum(1 for w in words if w.lower() in filler_words)
    score -= filler_count * 1.0
    has_number = any(c.isdigit() for c in headline)
    if has_number:
        score += 1.0
    is_question = words[0].lower().rstrip() in QUESTION_STARTERS or headline.endswith("?")
    if is_question:
        score += 0.5
    return max(0.0, min(score * CLARITY_MULTIPLIER, 10.0))


def _score_length(headline: str) -> float:
    length = len(headline)
    low, high = IDEAL_LENGTH_RANGE
    if low <= length <= high:
        return 10.0 * LENGTH_MULTIPLIER
    if length < low:
        diff = low - length
        return max(0.0, (10.0 - diff * 0.5) * LENGTH_MULTIPLIER)
    diff = length - high
    return max(0.0, (10.0 - diff * 0.3) * LENGTH_MULTIPLIER)


def _score_framework(headline: str, framework_id: str | None = None) -> float:
    score = 5.0
    words = headline.lower().split()
    stripped = headline.lower().strip()

    if stripped.startswith("how ") or stripped.startswith("how to"):
        if framework_id == "howto":
            score += 3.0
        else:
            score += 1.0
    if "?" in headline:
        if framework_id == "question":
            score += 3.0
        else:
            score += 1.0
    if any(c.isdigit() for c in headline):
        score += 1.0
    if any(w in POWER_WORDS for w in words):
        score += 1.0
    if any(w in ("but", "however", "yet") for w in words):
        if framework_id == "pas":
            score += 1.5
    if ":" in headline or "—" in headline or " - " in headline:
        score += 0.5

    return min(score * (FRAMEWORK_MULTIPLIER / 1.3), 10.0)


def score_headline(headline: str, framework_id: str | None = None) -> Score:
    emotional = _score_emotional(headline)
    clarity = _score_clarity(headline)
    length = _score_length(headline)
    framework = _score_framework(headline, framework_id)

    composite = (
        emotional * 0.30
        + clarity * 0.25
        + length * 0.20
        + framework * 0.25
    )

    return Score(
        emotional=round(emotional, 1),
        clarity=round(clarity, 1),
        length=round(length, 1),
        framework_adherence=round(framework, 1),
        composite=round(composite, 1),
    )
