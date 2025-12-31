from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from detect_person import detect_person
from pose import get_landmarks
from measurements import calculate_measurements
from report import generate_pdf
import cv2
import numpy as np
from io import BytesIO

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/measure")
async def measure(file: UploadFile = File(...), real_height_cm: float = 170, customer_name: str = "Customer"):
    # Read uploaded image
    image_bytes = await file.read()
    nparr = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Detect person
    person = detect_person_image(image)
    if person is None:
        return {"error": "No person detected"}

    # Pose
    landmarks = get_landmarks(person)
    if landmarks is None:
        return {"error": "Pose not detected"}

    # Measurements
    measurements = calculate_measurements(landmarks, real_height_cm)

    # Generate PDF
    pdf_file = generate_pdf(measurements, customer_name)

    return {"measurements": measurements, "pdf_file": pdf_file}

# Helper for detect_person to accept numpy image
def detect_person_image(image):
    from ultralytics import YOLO
    model = YOLO("yolov8n.pt")
    results = model(image)
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            if cls == 0:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                person = image[y1:y2, x1:x2]
                return person
    return None
