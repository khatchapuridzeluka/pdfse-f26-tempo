"""Decision logic: collect verdicts per person, decide every CHECK_INTERVAL seconds,
capture each (person, category) only once."""
import time
from collections import Counter, defaultdict
from typing import Callable, Dict, List, Optional, Tuple

import cv2

from tempo.types import TrackedPerson, Verdict, iou

RED, GREEN, GREY = (0, 0, 255), (0, 200, 0), (160, 160, 160)


def draw(frame, people: List[TrackedPerson], verdicts: Dict[int, List[Verdict]],
         highlight: Optional[int] = None):
    """Draw boxes: red = violation, green = compliant, grey = undecided."""
    out = frame.copy()
    for p in people:
        vs = verdicts.get(p.track_id, [])
        bad = [v for v in vs if v.is_violation]
        color = RED if bad else (GREEN if vs else GREY)
        text = f"#{p.track_id} " + (", ".join(v.label for v in vs) if vs else "person")
        thick = 6 if p.track_id == highlight else 3
        x1, y1, x2, y2 = p.box
        cv2.rectangle(out, (x1, y1), (x2, y2), color, thick)
        for item in p.ppe:
            cv2.rectangle(out, item.box[:2], item.box[2:], color, 2)
        (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.9, 2)
        cv2.rectangle(out, (x1, y1 - th - 12), (x1 + tw + 8, y1), color, -1)
        cv2.putText(out, text, (x1 + 4, y1 - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
    return out


class Monitor:
    def __init__(self, rules, store, check_interval=10, min_observations=3, min_agreement=0.6,
                 dedup_iou=0.5, dedup_memory_min=30, clock: Callable[[], float] = time.time):
        self.rules = rules
        self.store = store
        self.check_interval = check_interval
        self.min_obs = min_observations
        self.min_agree = min_agreement
        self.dedup_iou = dedup_iou
        self.dedup_memory = dedup_memory_min * 60
        self.clock = clock

        self.window_start = clock()
        # (track_id, rule) -> list of Verdict|None seen in the current window
        self.history: Dict[Tuple[int, str], List[Optional[Verdict]]] = defaultdict(list)
        # track_id -> (person, frame) last time we saw them, used for the capture image
        self.last_seen: Dict[int, Tuple[TrackedPerson, object]] = {}
        self.captured = set()                      # {(track_id, category)}
        self.recent_boxes: List[Tuple[float, str, tuple]] = []  # (time, category, box)

    def observe(self, frame, people: List[TrackedPerson]) -> Dict[int, List[Verdict]]:
        """Call for every analysed frame. Returns current verdicts (for drawing)."""
        current = {}
        for p in people:
            vs = []
            for rule in self.rules:
                v = rule.evaluate(p)
                self.history[(p.track_id, rule.name)].append(v)
                if v:
                    vs.append(v)
            current[p.track_id] = vs
            self.last_seen[p.track_id] = (p, frame)

        if self.clock() - self.window_start >= self.check_interval:
            self._decide()
        return current

    def _decide(self):
        now = self.clock()
        self.recent_boxes = [r for r in self.recent_boxes if now - r[0] < self.dedup_memory]

        for (tid, _rule), seen in self.history.items():
            decided = [v for v in seen if v is not None]
            if len(decided) < self.min_obs:
                continue
            verdict, count = Counter(decided).most_common(1)[0]
            if count / len(seen) < self.min_agree:
                continue
            if (tid, verdict.category) in self.captured:
                continue  # already captured this person for this category
            person, frame = self.last_seen[tid]
            if any(cat == verdict.category and iou(box, person.box) >= self.dedup_iou
                   for _, cat, box in self.recent_boxes):
                self.captured.add((tid, verdict.category))  # same person, new tracker ID
                continue

            current = {tid: [verdict]}
            annotated = draw(frame, [person], current, highlight=tid)
            self.store.save(annotated, frame, person, verdict)
            self.captured.add((tid, verdict.category))
            self.recent_boxes.append((now, verdict.category, person.box))

        self.history.clear()
        self.window_start = now
