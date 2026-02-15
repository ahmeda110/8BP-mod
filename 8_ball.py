import cv2
import numpy as np
import mss

from overlay import Overlay
from focus_8ball_tab import focus_8ball_tab

# Focus Chrome tab once
focus_8ball_tab()

overlay = Overlay()
sct = mss.mss()
monitor = sct.monitors[1]  # full screen

prev_table = None
prev_line = None

def find_table(frame):
    """
    Robust table detection using color + shape + size + aspect ratio.
    """
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Tuned specifically for 8 Ball Pool felt (blue-green)
    lower_felt = np.array([80, 30, 30])
    upper_felt = np.array([120, 255, 255])
    mask = cv2.inRange(hsv, lower_felt, upper_felt)

    kernel = np.ones((25, 25), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    best = None
    best_score = 0

    for c in contours:
        x, y, w, h = cv2.boundingRect(c)
        area = w * h
        aspect = w / float(h)

        if area < 250_000:
            continue

        if not (1.6 < aspect < 2.2):
            continue

        rect_area = cv2.contourArea(c)
        solidity = rect_area / area

        if solidity < 0.6:
            continue

        score = area * solidity
        if score > best_score:
            best = (x, y, w, h)
            best_score = score

    return best


def detect_cue(table):
    global prev_line

    hsv = cv2.cvtColor(table, cv2.COLOR_BGR2HSV)

    lower_felt = np.array([80, 30, 30])
    upper_felt = np.array([120, 255, 255])
    felt_mask = cv2.inRange(hsv, lower_felt, upper_felt)

    mask = cv2.bitwise_not(felt_mask)
    edges = cv2.Canny(mask, 40, 140)

    lines = cv2.HoughLinesP(
        edges,
        1,
        np.pi / 180,
        threshold=80,
        minLineLength=140,
        maxLineGap=10
    )

    if lines is None:
        return prev_line

    best = max(
        lines,
        key=lambda l: (l[0][2]-l[0][0])**2 + (l[0][3]-l[0][1])**2
    )[0]

    prev_line = best
    return best


while True:
    if not overlay.refresh():
        break

    img = np.array(sct.grab(monitor))
    frame = img[:, :, :3]

    # Lock table once detected
    if prev_table is None:
        table = find_table(frame)
        if table is not None:
            prev_table = table
        overlay.display(30)
        continue

    x, y, w, h = prev_table
    roi = frame[y:y+h, x:x+w]

    cue = detect_cue(roi)

    if cue is not None:
        x1, y1, x2, y2 = cue
        overlay.draw_extended_line(
            x + x1,
            y + y1,
            x + x2,
            y + y2,
            color=(255, 0, 0),
            thickness=4
        )

    overlay.display(120)
