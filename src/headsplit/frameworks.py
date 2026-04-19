"""Copywriting framework definitions for headline generation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Framework:
    id: str
    name: str
    description: str
    template: str
    example: str


FRAMEWORKS: dict[str, Framework] = {
    "aida": Framework(
        id="aida",
        name="AIDA",
        description="Attention → Interest → Desire → Action",
        template="Hook attention, build interest, create desire, drive action",
        example="Stop Wasting Hours on Headlines — Your Best Title Is One Click Away",
    ),
    "pas": Framework(
        id="pas",
        name="PAS",
        description="Problem → Agitate → Solution",
        template="State the problem, amplify the pain, present the solution",
        example="Your Headlines Are Costing You Readers. Here's How to Fix It.",
    ),
    "4u": Framework(
        id="4u",
        name="4U",
        description="Useful, Urgent, Unique, Ultra-specific",
        template="Combine utility, urgency, uniqueness, and specificity",
        example="7 Headline Formulas That Boosted Click-Through Rates by 340%",
    ),
    "bab": Framework(
        id="bab",
        name="BAB",
        description="Before → After → Bridge",
        template="Paint the current state, show the ideal, bridge the gap",
        example="From Boring Titles to Irresistible Headlines in 30 Seconds",
    ),
    "fab": Framework(
        id="fab",
        name="FAB",
        description="Feature → Advantage → Benefit",
        template="State what it does, explain the advantage, show the benefit",
        example="Multi-Framework Headline Scoring — Write Less, Convert More",
    ),
    "question": Framework(
        id="question",
        name="Question",
        description="Engaging question that creates curiosity",
        template="Ask a compelling question your audience wants answered",
        example="Are You Making These 5 Headline Mistakes Right Now?",
    ),
    "howto": Framework(
        id="howto",
        name="How-To",
        description="Direct instructional promise",
        template="Show exactly how to achieve a desired outcome",
        example="How to Write Headlines That Get 3x More Engagement",
    ),
    "curiosity": Framework(
        id="curiosity",
        name="Curiosity Gap",
        description="Open a knowledge gap the reader must close",
        template="Tease surprising information without revealing everything",
        example="The One Word Change That Doubled Our Conversion Rate",
    ),
}


def get_framework(framework_id: str) -> Framework:
    if framework_id not in FRAMEWORKS:
        raise ValueError(
            f"Unknown framework '{framework_id}'. "
            f"Available: {', '.join(FRAMEWORKS.keys())}"
        )
    return FRAMEWORKS[framework_id]


def get_all_frameworks() -> list[Framework]:
    return list(FRAMEWORKS.values())
