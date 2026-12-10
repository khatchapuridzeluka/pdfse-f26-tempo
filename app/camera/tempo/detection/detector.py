"""YOLO wrappers: person tracking + PPE (helmet) detection, and matching PPE to people."""
from typing import List

from ultralytics import YOLO

from tempo.types import Detection, TrackedPerson


def _device_kwargs(device):
    return {"device": device} if device else {}


class PersonTracker:
    """Detects people and gives each one a stable track ID across frames (ByteTrack)."""

    PERSON_CLASS = 0  # COCO "person"

    def __init__(self, weights, conf=0.25, imgsz=640, device=""):
        self.model = YOLO(weights)
        self.kw = dict(conf=conf, imgsz=imgsz, classes=[self.PERSON_CLASS],
                       persist=True, tracker="bytetrack.yaml", verbose=False,
                       **_device_kwargs(device))

    def track(self, frame) -> List[TrackedPerson]:
        r = self.model.track(frame, **self.kw)[0]
        people = []
        if r.boxes is None or r.boxes.id is None:
            return people
        for box, tid, conf in zip(r.boxes.xyxy.tolist(), r.boxes.id.tolist(), r.boxes.conf.tolist()):
            people.append(TrackedPerson(int(tid), tuple(int(v) for v in box), float(conf)))
        return people


class PPEDetector:
    """Detects PPE items (for the default model: 'Hardhat' / 'NO-Hardhat' heads)."""

    def __init__(self, weights, conf=0.3, imgsz=960, device=""):
        self.model = YOLO(weights)
        self.names = self.model.names
        self.kw = dict(conf=conf, imgsz=imgsz, verbose=False, **_device_kwargs(device))

    def detect(self, frame) -> List[Detection]:
        r = self.model(frame, **self.kw)[0]
        return [Detection(tuple(int(v) for v in box), float(conf), self.names[int(cls)])
                for box, conf, cls in zip(r.boxes.xyxy.tolist(), r.boxes.conf.tolist(),
                                          r.boxes.cls.tolist())]


def attach_ppe_to_people(people: List[TrackedPerson], items: List[Detection],
                         head_margin: float = 0.25) -> None:
    """Give each PPE item to the person whose box contains its centre.
    The person box is extended upwards a bit because heads/helmets often stick out of it.
    If several people match, the smallest box wins (the nearest / most specific person)."""
    for item in items:
        cx = (item.box[0] + item.box[2]) / 2
        cy = (item.box[1] + item.box[3]) / 2
        best, best_area = None, None
        for p in people:
            x1, y1, x2, y2 = p.box
            top = y1 - head_margin * (y2 - y1)
            if x1 <= cx <= x2 and top <= cy <= y2:
                area = (x2 - x1) * (y2 - y1)
                if best is None or area < best_area:
                    best, best_area = p, area
        if best is not None:
            best.ppe.append(item)
