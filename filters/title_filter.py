"""Title matching shared by every job-board scraper."""

import re
from typing import Iterable, List

from models.job import Job


def _normalize(value: str) -> str:
    """Make title matching insensitive to punctuation and whitespace."""
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", value.lower())).strip()


def is_title_relevant(title: str, target_titles: Iterable[str]) -> bool:
    """Return True only when a job title contains one configured HR role."""
    normalized_title = _normalize(title)
    return any(
        normalized_target and normalized_target in normalized_title
        for target in target_titles
        if (normalized_target := _normalize(target))
    )


def filter_relevant_titles(jobs: Iterable[Job], target_titles: Iterable[str]) -> List[Job]:
    """Keep only jobs whose titles match a configured HR role."""
    return [job for job in jobs if is_title_relevant(job.title, target_titles)]
