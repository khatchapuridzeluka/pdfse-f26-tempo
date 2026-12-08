"""Saves captures as:
    captures/<category>/<YYYY-MM-DD>/<HHMMSS>_id<track>.jpg        full annotated frame
    captures/<category>/<YYYY-MM-DD>/<HHMMSS>_id<track>_crop.jpg   the person only
and appends a row to captures/log.csv for every capture.
"""
import csv
import os
from datetime import datetime

import cv2

from tempo.types import TrackedPerson, Verdict


class CaptureStore:
    def __init__(self, root="captures"):
        self.root = root
        os.makedirs(root, exist_ok=True)
        self.log_path = os.path.join(root, "log.csv")
        if not os.path.exists(self.log_path):
            with open(self.log_path, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(["time", "category", "track_id", "person_conf",
                                        "x1", "y1", "x2", "y2", "image", "crop"])

    def save(self, frame_annotated, frame_raw, person: TrackedPerson, verdict: Verdict, when=None):
        when = when or datetime.now()
        folder = os.path.join(self.root, *verdict.category.split("/"), when.strftime("%Y-%m-%d"))
        os.makedirs(folder, exist_ok=True)
        stem = f"{when.strftime('%H%M%S')}_id{person.track_id}"
        image_path = os.path.join(folder, stem + ".jpg")
        crop_path = os.path.join(folder, stem + "_crop.jpg")

        cv2.imwrite(image_path, frame_annotated, [cv2.IMWRITE_JPEG_QUALITY, 92])
        x1, y1, x2, y2 = person.box
        h, w = frame_raw.shape[:2]
        pad = int(0.15 * (y2 - y1))
        crop = frame_raw[max(0, y1 - pad):min(h, y2 + pad), max(0, x1 - pad):min(w, x2 + pad)]
        if crop.size:
            cv2.imwrite(crop_path, crop, [cv2.IMWRITE_JPEG_QUALITY, 95])

        with open(self.log_path, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([when.isoformat(timespec="seconds"), verdict.category,
                                    person.track_id, round(person.conf, 2), *person.box,
                                    image_path, crop_path])
        print(f"[capture] {verdict.label:<11} id{person.track_id} -> {image_path}")
        return image_path
