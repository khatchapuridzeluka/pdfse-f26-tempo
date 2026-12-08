"""
Tempo settings. Change values here - no need to touch the code.
Every value can also be overridden with an environment variable of the same name.
"""
import os

# Load secrets from a local .env file (never committed - see .env.example).
_env_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
if os.path.exists(_env_file):
    with open(_env_file, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def _env(name, default, cast=str):
    value = os.getenv(name)
    return default if value is None else cast(value)


# ---------------- Camera ----------------
CAMERA_IP = _env("CAMERA_IP", "")
CAMERA_USER = _env("CAMERA_USER", "")   # Tapo "Camera Account", not the Tapo login
CAMERA_PASS = _env("CAMERA_PASS", "")
STREAM = _env("STREAM", "stream1")               # stream1 = 2K, stream2 = low-res
ENABLE_PTZ = _env("ENABLE_PTZ", True, lambda v: v.lower() == "true")

# Use a video file instead of the camera (handy for testing). Empty = camera.
VIDEO_SOURCE = _env("VIDEO_SOURCE", "")

# ---------------- Models ----------------
PERSON_MODEL = _env("PERSON_MODEL", "models/yolo11n.pt")
PPE_MODEL = _env("PPE_MODEL", "models/hardhat_yolov8n.pt")   # classes: Hardhat, NO-Hardhat
PERSON_CONF = _env("PERSON_CONF", 0.25, float)
PPE_CONF = _env("PPE_CONF", 0.30, float)
PERSON_IMGSZ = _env("PERSON_IMGSZ", 640, int)
PPE_IMGSZ = _env("PPE_IMGSZ", 960, int)          # bigger = finds smaller heads, but slower
DEVICE = _env("DEVICE", "")                      # "" = auto, "cpu", "0" = first GPU

# ---------------- Capture logic ----------------
CHECK_INTERVAL_SEC = _env("CHECK_INTERVAL_SEC", 10, float)   # decide + capture every N seconds
MIN_OBSERVATIONS = _env("MIN_OBSERVATIONS", 3, int)          # frames a person must be seen in a window
MIN_AGREEMENT = _env("MIN_AGREEMENT", 0.6, float)            # share of frames that must agree
# A new track that overlaps an already-captured one this much counts as the same person
# (protects against tracker ID switches for people who stay in place).
DEDUP_IOU = _env("DEDUP_IOU", 0.5, float)
DEDUP_MEMORY_MIN = _env("DEDUP_MEMORY_MIN", 30, float)

CAPTURE_DIR = _env("CAPTURE_DIR", "captures")

# ---------------- Display ----------------
SHOW_WINDOW = _env("SHOW_WINDOW", True, lambda v: v.lower() == "true")
FULLSCREEN = _env("FULLSCREEN", True, lambda v: v.lower() == "true")
