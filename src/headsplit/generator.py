"""Headline generation engine — produces variants across copywriting frameworks."""

from __future__ import annotations

import random
import re
from dataclasses import dataclass

from .frameworks import Framework, get_framework, get_all_frameworks
from .scorer import Score, score_headline


@dataclass(frozen=True)
class Variant:
    headline: str
    framework_id: str
    framework_name: str
    score: Score

    def to_dict(self) -> dict:
        return {
            "headline": self.headline,
            "framework": self.framework_id,
            "framework_name": self.framework_name,
            "score": self.score.to_dict(),
        }


def _extract_key_info(topic: str) -> dict[str, str]:
    topic = topic.strip()
    number_match = re.search(r"\d+", topic)
    number = number_match.group() if number_match else str(random.randint(3, 10))
    clean = re.sub(r"[^\w\s]", "", topic).strip()
    words = clean.split()
    subject = " ".join(words[:4]) if len(words) > 4 else clean
    if len(words) > 2:
        short_subject = " ".join(words[:2])
    else:
        short_subject = subject
    return {
        "subject": subject,
        "short_subject": short_subject,
        "number": number,
        "topic": topic,
    }


def _generate_aida(info: dict[str, str]) -> list[str]:
    s, n, t = info["subject"], info["number"], info["topic"]
    return [
        f"Stop Scrolling — {t} Will Change How You Think",
        f"Discover Why {s} Matters More Than You Realize",
        f"Want Better Results with {s}? Start Here",
        f"The {s} Secret Top Creators Won't Share",
        f"Unlock the Power of {s} — Before Your Competitors Do",
    ]


def _generate_pas(info: dict[str, str]) -> list[str]:
    s, n, t = info["subject"], info["number"], info["topic"]
    return [
        f"Your Approach to {s} Is Wrong. Here's Why.",
        f"Struggling with {s}? You're Not Alone — But You Can Fix It",
        f"{n} {s} Mistakes That Are Hurting Your Results",
        f"Why Most People Fail at {s} (And How to Avoid It)",
        f"If You're Not Doing {s} Right, You're Wasting Time",
    ]


def _generate_4u(info: dict[str, str]) -> list[str]:
    s, n, t = info["subject"], info["number"], info["topic"]
    return [
        f"{n} Proven Ways to Master {s} by This Weekend",
        f"The Complete Guide to {s} — Updated for 2025",
        f"Exactly How I Used {s} to Get {n}x Better Results",
        f"{n} {s} Techniques You Can Apply Right Now",
        f"The Only {s} Checklist You'll Ever Need",
    ]


def _generate_bab(info: dict[str, str]) -> list[str]:
    s, n, t = info["subject"], info["number"], info["topic"]
    return [
        f"From {s} Beginner to Expert in {n} Simple Steps",
        f"The {s} Transformation: Where You Are vs. Where You Could Be",
        f"Stop Guessing at {s} — Here's the Proven Path Forward",
        f"Before vs. After: How {s} Changes Everything",
        f"Your {s} Breakthrough Starts with This One Shift",
    ]


def _generate_fab(info: dict[str, str]) -> list[str]:
    s, n, t = info["subject"], info["number"], info["topic"]
    return [
        f"Smart {s}: Save {n} Hours Every Week Automatically",
        f"Automate Your {s} Workflow — Focus on What Matters",
        f"Why {n} Teams Switched to Better {s} Last Month",
        f"{s} Made Simple: Less Effort, More Impact",
        f"The {s} Advantage Your Competitors Don't Know About",
    ]


def _generate_question(info: dict[str, str]) -> list[str]:
    s, n, t = info["subject"], info["number"], info["topic"]
    return [
        f"Are You Getting {s} Wrong?",
        f"What If Everything You Knew About {s} Was Wrong?",
        f"Why Do {n}% of People Ignore {s}?",
        f"Is Your {s} Strategy Actually Working?",
        f"Can You Really Master {s} in Just {n} Days?",
    ]


def _generate_howto(info: dict[str, str]) -> list[str]:
    s, n, t = info["subject"], info["number"], info["topic"]
    return [
        f"How to Master {s} Without the Overwhelm",
        f"How {n} Simple Tweaks Transformed My Approach to {s}",
        f"How to Get Started with {s} (Even If You're a Beginner)",
        f"How to Use {s} to {n}x Your Results — Step by Step",
        f"How the Best in the Business Approach {s}",
    ]


def _generate_curiosity(info: dict[str, str]) -> list[str]:
    s, n, t = info["subject"], info["number"], info["topic"]
    return [
        f"The {s} Trick Nobody Talks About",
        f"What I Learned About {s} After {n} Months of Testing",
        f"This One {s} Insight Changed Everything for Me",
        f"The Surprising Truth Behind Effective {s}",
        f"Why the Best {s} Strategy Isn't What You Think",
    ]


_GENERATORS = {
    "aida": _generate_aida,
    "pas": _generate_pas,
    "4u": _generate_4u,
    "bab": _generate_bab,
    "fab": _generate_fab,
    "question": _generate_question,
    "howto": _generate_howto,
    "curiosity": _generate_curiosity,
}


def generate_variants(
    topic: str,
    count: int = 10,
    framework_ids: list[str] | None = None,
) -> list[Variant]:
    if framework_ids:
        frameworks = [get_framework(fid) for fid in framework_ids]
    else:
        frameworks = get_all_frameworks()

    info = _extract_key_info(topic)
    all_headlines: list[tuple[str, Framework]] = []

    for fw in frameworks:
        generator = _GENERATORS[fw.id]
        headlines = generator(info)
        all_headlines.extend((h, fw) for h in headlines)

    random.shuffle(all_headlines)
    selected = all_headlines[:count] if count < len(all_headlines) else all_headlines

    variants = []
    for headline, fw in selected:
        sc = score_headline(headline, fw.id)
        variants.append(
            Variant(
                headline=headline,
                framework_id=fw.id,
                framework_name=fw.name,
                score=sc,
            )
        )

    variants.sort(key=lambda v: v.score.composite, reverse=True)
    return variants
