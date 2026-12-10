# Tempo – helmet monitor

Watches the Tapo camera, finds people, checks for a helmet, and every 10 seconds
saves a screenshot of each new person (each person is captured only once per category).

## Run
```
pip install -r requirements.txt
copy .env.example .env        (Mac/Linux: cp .env.example .env)
```
Fill in `CAMERA_IP`, `CAMERA_USER`, `CAMERA_PASS` in `.env` (Tapo app > Advanced Settings > Camera Account), then:
```
python main.py
```
Keys: arrows/WASD move the camera, z zoom area, r reset zoom, q quit.
Boxes on screen: red = no helmet, green = helmet/hat, grey = head not visible yet.

## Output
```
captures/
  log.csv                                   one row per capture
  violations/no_helmet/2026-12-03/          people WITHOUT a helmet
      171849_id1.jpg                        full frame, person marked
      171849_id1_crop.jpg                   person only
  compliant/helmet_or_hat/2026-12-03/       people WITH a helmet or hat
```

## Project layout
```
main.py                 entry point: video window + background AI worker
config.py               all settings (camera, models, 10s interval, thresholds)
tempo/camera/           RTSP reader (stream.py) and pan/tilt (ptz.py)
tempo/detection/        YOLO person tracking + PPE detection, matching helmets to people
tempo/rules/            safety rules -> one file per rule (helmet.py)
tempo/monitor.py        every 10s: decide, de-duplicate, capture
tempo/storage/          saves images into captures/<category>/<date>/
models/                 yolo11n.pt (people), hardhat_yolov8n.pt (Hardhat / NO-Hardhat)
tools/test_on_image.py  test the pipeline on a saved image, no camera needed
```

## How "don't capture twice" works
- Each person gets a track ID (ByteTrack). A person is captured once per category.
- A verdict needs ≥3 frames in the 10s window and ≥60% agreement (stops flickering false alarms).
- If the tracker loses someone and gives a new ID, but the box is in the same place (IoU ≥ 0.5)
  as an earlier capture in the last 30 min, it counts as the same person.
- Someone who leaves the view and comes back later gets a new ID and is captured again.

## Adding a new rule (e.g. vests)
1. Use a PPE model that has vest classes (set `PPE_MODEL` in config.py).
2. Create `tempo/rules/vest.py` with a `Rule` subclass returning e.g.
   `Verdict("violations/no_vest", "NO VEST", True, "vest")`.
3. Add it to `default_rules()` in `tempo/rules/__init__.py`. New folders are created automatically.
