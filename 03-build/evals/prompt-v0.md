# Version zero: the helmet detector as it runs today

Our AI feature has no text prompt. It is two vision models and a few fixed rules, all in the browser. This file is the "prompt": every setting that decides what the owner is told. Copied from `app/web/js/pipeline.js` and `app/web/js/tracker.js` on `main`, 30 Nov.

## Step 1: find people

- Model: `efficientdet_lite0.tflite` (MediaPipe object detector), class `person` only
- The frame is shrunk so its long side is 640 px
- Keep a person if the score is at least **0.5**; at most **8** people, the **6** biggest are checked
- Drop a person shorter than **10%** of the frame height (too small to judge)
- If the top of the box touches the top **2%** of the frame, the head is cut off: shown grey, "head not in view", never judged

## Step 2: helmet or not

- Model: `gear_guard_net.onnx` (Qualcomm GearGuardNet), classes helmet and vest
- Input: the person's box, 10% wider on each side and 15% taller at the top, letterboxed to 192 x 320
- A helmet counts only if its score is at least **0.35** and its centre is in the top **45%** of the crop (on the head, not in a hand or on a belt)
- Vest is detected (score 0.4) but not used for alerts

## Step 3: decide, frame by frame

- Each person is followed across frames (box overlap at least 0.3; forgotten after 1 s unseen)
- The last **5** frames vote; a verdict needs at least **3** votes; the majority wins, a tie keeps the old verdict
- **NO HELMET** is confirmed only after the verdict has stayed "no helmet" for **1.5 s**. Before that the box is dashed: "NO HELMET?"

## Step 4: what the owner gets

- One confirmed NO HELMET opens one alert card with a snapshot (one open alert per site and camera)
- The owner opens it, looks at the photo himself, gets it fixed, and taps Resolved. Nothing is sent to anyone automatically

## Known weak spots (from our own tests)

- Wide site shots: people far from the camera are under 10% of the frame and are never checked (TT, 26 Nov: 0 or 1 of 4 to 5 workers found)
- A close-up bare head can flip to HELMET after a few seconds (TT, 26 Nov)
- A small worker on scaffolding stayed "NO HELMET?" and never confirmed (GG, 30 Nov, eval case 03)
