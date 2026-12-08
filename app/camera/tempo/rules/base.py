from abc import ABC, abstractmethod
from typing import Optional

from tempo.types import TrackedPerson, Verdict


class Rule(ABC):
    """A safety rule looks at one person (with their matched PPE) and returns a Verdict,
    or None when it can't tell (e.g. head not visible)."""

    name: str = "rule"

    @abstractmethod
    def evaluate(self, person: TrackedPerson) -> Optional[Verdict]:
        ...
