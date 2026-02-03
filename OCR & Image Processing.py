import cv2, os, time
from datetime import datetime

DECISIONS = {}

def log_to_firestore(collection, data):
    data["ts"] = datetime.utcnow()
    try:
        db.collection(collection).add(data)
    except Exception as e:
        print(f"[Firestore] Error: {e}")

def save_image(img, tag="plate"):
    os.makedirs("runs", exist_ok=True)
    path = f"runs/{tag}_{int(time.time())}.jpg"
    cv2.imwrite(path, img)
    return path

def get_frame():
    cap = cv2.VideoCapture(PHONE_STREAM_URL)
    ok, frame = cap.read()
    cap.release()
    if ok:
        return frame
    return None

def detect_and_ocr(frame):
    results = model.predict(frame, verbose=False)
    for r in results:
        if not hasattr(r, "boxes"):
            continue
