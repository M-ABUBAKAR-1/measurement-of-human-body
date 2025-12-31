from detect_person import detect_person
from pose import get_landmarks
from measurements import calculate_measurements
from report import generate_pdf

IMAGE_PATH = "images/person.jpg"
REAL_HEIGHT_CM = 170   # User input
CUSTOMER_NAME = "Abubakar"

person = detect_person(IMAGE_PATH)
if person is None:
    print("❌ No person detected")
    exit()

landmarks = get_landmarks(person)
if landmarks is None:
    print("❌ Pose not detected")
    exit()

measurements = calculate_measurements(landmarks, REAL_HEIGHT_CM)

print("\n📐 BODY MEASUREMENTS (cm)\n")
for k, v in measurements.items():
    print(f"{k.replace('_',' ').title():<20}: {round(v,1)}")

pdf_file = generate_pdf(measurements, CUSTOMER_NAME)
print(f"\n✅ PDF Generated: {pdf_file}")
