"""Offline test: run the full pipeline on one image (no camera needed).

    python tools/test_on_image.py path/to/snapshot.png

Simulates 3 check windows with the same image: the first should capture,
the next ones must NOT re-capture the same people."""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import cv2

import config
from tempo.detection import PersonTracker, PPEDetector, attach_ppe_to_people
from tempo.monitor import Monitor
from tempo.rules import default_rules
from tempo.storage import CaptureStore

img = cv2.imread(sys.argv[1])
assert img is not None, "could not read image"
out_dir = sys.argv[2] if len(sys.argv) > 2 else tempfile.mkdtemp(prefix="tempo_test_")

t = [0.0]
tracker = PersonTracker(config.PERSON_MODEL, config.PERSON_CONF, config.PERSON_IMGSZ, config.DEVICE)
ppe = PPEDetector(config.PPE_MODEL, config.PPE_CONF, config.PPE_IMGSZ, config.DEVICE)
store = CaptureStore(out_dir)
monitor = Monitor(default_rules(), store, config.CHECK_INTERVAL_SEC, config.MIN_OBSERVATIONS,
                  config.MIN_AGREEMENT, config.DEDUP_IOU, config.DEDUP_MEMORY_MIN, clock=lambda: t[0])

for window in range(3):
    for _ in range(6):
        people = tracker.track(img)
        attach_ppe_to_people(people, ppe.detect(img))
        verdicts = monitor.observe(img, people)
        t[0] += 2.0
    print(f"window {window}: people={[(p.track_id, [v.label for v in verdicts.get(p.track_id, [])]) for p in people]}")

print("\nSaved files:")
for root, _, files in os.walk(out_dir):
    for f in sorted(files):
        print(" ", os.path.relpath(os.path.join(root, f), out_dir))
