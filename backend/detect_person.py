import cv2
from ultralytics import YOLO

# Load YOLO model (download once)
model = YOLO("yolov8n.pt")

def detect_person(image_path):
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError("Image not found")

    results = model(image)

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            if cls == 0:  # person class
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                person = image[y1:y2, x1:x2]
                return person

    return None
