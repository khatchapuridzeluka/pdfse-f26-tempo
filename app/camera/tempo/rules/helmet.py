from typing import Optional

from tempo.rules.base import Rule
from tempo.types import TrackedPerson, Verdict


class HelmetRule(Rule):
    """Person with a bare head -> violation. Person with a helmet/hat -> compliant.
    Labels match the default PPE model (Hardhat / NO-Hardhat)."""

    name = "helmet"
    WITH = {"hardhat", "helmet", "hard_hat", "hat"}
    WITHOUT = {"no-hardhat", "no_hardhat", "no-helmet", "no_helmet", "head"}

    NO_HELMET = Verdict("violations/no_helmet", "NO HELMET", True, name)
    HAS_HEADWEAR = Verdict("compliant/helmet_or_hat", "HELMET/HAT", False, name)

    def evaluate(self, person: TrackedPerson) -> Optional[Verdict]:
        heads = [d for d in person.ppe if d.label.lower() in self.WITH | self.WITHOUT]
        if not heads:
            return None  # head not visible / not detected -> undecided
        head = max(heads, key=lambda d: d.conf)
        return self.HAS_HEADWEAR if head.label.lower() in self.WITH else self.NO_HELMET
