"""Shared data types used across camera, detection, rules and storage."""
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

Box = Tuple[int, int, int, int]  # x1, y1, x2, y2 in full-frame pixels


@dataclass
class Detection:
    box: Box
    conf: float
    label: str


@dataclass
class TrackedPerson:
    track_id: int
    box: Box
    conf: float
    ppe: List[Detection] = field(default_factory=list)  # PPE items matched to this person


@dataclass(frozen=True)
class Verdict:
    """What a rule concluded about one person."""
    category: str        # folder path under captures/, e.g. "violations/no_helmet"
    label: str           # short text drawn on screen, e.g. "NO HELMET"
    is_violation: bool
    rule: str            # which rule produced it, e.g. "helmet"


def iou(a: Box, b: Box) -> float:
    x1, y1 = max(a[0], b[0]), max(a[1], b[1])
    x2, y2 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0, x2 - x1) * max(0, y2 - y1)
    if inter == 0:
        return 0.0
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    return inter / float(area(a) + area(b) - inter)
