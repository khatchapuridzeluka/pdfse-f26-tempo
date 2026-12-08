"""
Tempo - live helmet monitoring from a Tapo camera.

    python main.py

Keys: arrows/WASD = move camera, z = zoom area, r = reset zoom, q = quit
Captures go to captures/violations/... and captures/compliant/...
"""
import os
import sys

# Hide harmless FFmpeg "SEI truncated" warnings (Tapo adds custom metadata).
os.environ["OPENCV_FFMPEG_LOGLEVEL"] = "-8"
try:
    sys.stderr = os.fdopen(os.dup(2), "w", buffering=1)
    os.dup2(os.open(os.devnull, os.O_WRONLY), 2)
except OSError:
    pass

import threading
import time

import cv2

import config
from tempo.camera import LatestFrame, TapoPTZ, build_rtsp_url
from tempo.detection import PersonTracker, PPEDetector, attach_ppe_to_people
from tempo.monitor import Monitor, draw
from tempo.rules import default_rules
from tempo.storage import CaptureStore

os.chdir(os.path.dirname(os.path.abspath(__file__)))  # so models/ and captures/ are found


class DetectionWorker(threading.Thread):
    """Runs YOLO in the background so the video window stays smooth."""

    def __init__(self, cam, tracker, ppe, monitor):
        super().__init__(daemon=True)
        self.cam, self.tracker, self.ppe, self.monitor = cam, tracker, ppe, monitor
        self.running = True
        self.people, self.verdicts = [], {}
        self.fps = 0.0
        self.lock = threading.Lock()

    def run(self):
        last_id = -1
        while self.running:
            frame_id, frame = self.cam.read()
            if frame is None or frame_id == last_id:
                time.sleep(0.01)
                continue
            last_id = frame_id
            t0 = time.time()
            people = self.tracker.track(frame)
            attach_ppe_to_people(people, self.ppe.detect(frame))
            verdicts = self.monitor.observe(frame, people)
            with self.lock:
                self.people, self.verdicts = people, verdicts
                self.fps = 0.8 * self.fps + 0.2 / max(time.time() - t0, 1e-3)

    def latest(self):
        with self.lock:
            return list(self.people), dict(self.verdicts), self.fps


def main():
    if not config.VIDEO_SOURCE and not (config.CAMERA_IP and config.CAMERA_USER and config.CAMERA_PASS):
        sys.exit("Camera not configured: copy .env.example to .env and fill in "
                 "CAMERA_IP, CAMERA_USER, CAMERA_PASS.")
    source = config.VIDEO_SOURCE or build_rtsp_url(
        config.CAMERA_IP, config.CAMERA_USER, config.CAMERA_PASS, config.STREAM)
    print(f"Source: {config.VIDEO_SOURCE or f'rtsp://{config.CAMERA_IP}:554/{config.STREAM}'}")

    print("Loading models...")
    tracker = PersonTracker(config.PERSON_MODEL, config.PERSON_CONF, config.PERSON_IMGSZ, config.DEVICE)
    ppe = PPEDetector(config.PPE_MODEL, config.PPE_CONF, config.PPE_IMGSZ, config.DEVICE)
    monitor = Monitor(default_rules(), CaptureStore(config.CAPTURE_DIR),
                      config.CHECK_INTERVAL_SEC, config.MIN_OBSERVATIONS, config.MIN_AGREEMENT,
                      config.DEDUP_IOU, config.DEDUP_MEMORY_MIN)

    cam = LatestFrame(source)
    worker = DetectionWorker(cam, tracker, ppe, monitor)
    worker.start()
    ptz = TapoPTZ(config.CAMERA_IP, config.CAMERA_USER, config.CAMERA_PASS) \
        if config.ENABLE_PTZ and not config.VIDEO_SOURCE else None

    print(f"Checking every {config.CHECK_INTERVAL_SEC:.0f}s. Captures -> {os.path.abspath(config.CAPTURE_DIR)}")
    print("Keys: arrows/WASD = move, z = zoom area, r = reset zoom, q = quit")

    win = "Tempo - helmet monitor (q to quit)"
    if config.SHOW_WINDOW:
        cv2.namedWindow(win, cv2.WINDOW_NORMAL)
        if config.FULLSCREEN:
            cv2.setWindowProperty(win, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    LEFT, RIGHT, UP, DOWN = {2424832, 65361}, {2555904, 65363}, {2490368, 65362}, {2621440, 65364}
    zoom = None
    try:
        while True:
            if not config.SHOW_WINDOW:
                time.sleep(0.5)
                continue
            _, frame = cam.read()
            if frame is not None:
                people, verdicts, fps = worker.latest()
                view = draw(frame, people, verdicts)
                cv2.putText(view, f"AI {fps:.1f} fps | people: {len(people)}", (20, 90),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
                if zoom:
                    x, y, w, h = zoom
                    view = cv2.resize(view[y:y + h, x:x + w], (view.shape[1], view.shape[0]),
                                      interpolation=cv2.INTER_CUBIC)
                cv2.imshow(win, view)

            raw = cv2.waitKeyEx(30)
            key = raw & 0xFF if raw != -1 else -1
            if ptz:
                if raw in LEFT or key == ord("a"):
                    ptz.move(-1, 0)
                elif raw in RIGHT or key == ord("d"):
                    ptz.move(1, 0)
                elif raw in UP or key == ord("w"):
                    ptz.move(0, 1)
                elif raw in DOWN or key == ord("s"):
                    ptz.move(0, -1)
            if key == ord("q"):
                break
            if key == ord("r"):
                zoom = None
            if key == ord("z") and frame is not None:
                roi = cv2.selectROI(win, frame, showCrosshair=True)
                if roi[2] > 10 and roi[3] > 10:
                    zoom = tuple(int(v) for v in roi)
    except KeyboardInterrupt:
        pass
    finally:
        worker.running = False
        cam.stop()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
