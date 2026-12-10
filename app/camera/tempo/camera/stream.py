"""Reads a camera / video stream in the background and always keeps only the newest frame."""
import os
import threading
import time
from urllib.parse import quote

import cv2

# TCP avoids grey / smeared frames over Wi-Fi
os.environ.setdefault("OPENCV_FFMPEG_CAPTURE_OPTIONS", "rtsp_transport;tcp")


def build_rtsp_url(ip, user, password, stream="stream1", port=554):
    return f"rtsp://{quote(user, safe='')}:{quote(password, safe='')}@{ip}:{port}/{stream}"


class LatestFrame:
    """Background reader. read() returns (frame_id, frame) of the newest frame.
    Reconnects automatically when the stream drops."""

    def __init__(self, source):
        self.source = source
        self.frame = None
        self.frame_id = 0
        self.running = True
        self.lock = threading.Lock()
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()

    def _loop(self):
        is_file = not str(self.source).lower().startswith("rtsp")
        while self.running:
            cap = cv2.VideoCapture(self.source, cv2.CAP_FFMPEG)
            if not cap.isOpened():
                print("Can't open stream, retrying in 3s... "
                      "(check IP, Camera Account user/pass, same Wi-Fi)")
                time.sleep(3)
                continue
            print("Connected to video source.")
            fps = cap.get(cv2.CAP_PROP_FPS) or 15
            while self.running:
                ok, frame = cap.read()
                if not ok:
                    if not is_file:
                        print("Stream dropped, reconnecting...")
                    break
                if self.frame is None:
                    h, w = frame.shape[:2]
                    print(f"Stream resolution: {w}x{h}")
                with self.lock:
                    self.frame = frame
                    self.frame_id += 1
                if is_file:
                    time.sleep(1.0 / fps)  # play files at real speed
            cap.release()

    def read(self):
        with self.lock:
            if self.frame is None:
                return self.frame_id, None
            return self.frame_id, self.frame.copy()

    def stop(self):
        self.running = False
