import math

def dist(p1, p2):
    return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)

def calculate_measurements(landmarks, real_height_cm=170):
    head = landmarks[0]
    left_heel = landmarks[29]
    right_heel = landmarks[30]

    pixel_height = dist(head, left_heel)
    scale = real_height_cm / pixel_height

    measurements = {}

    # Shoulders
    measurements["shoulder_width"] = dist(
        landmarks[11], landmarks[12]) * scale

    # Chest (under arms)
    measurements["chest"] = dist(
        landmarks[23], landmarks[24]) * scale * 1.2

    # Waist (estimated mid torso)
    measurements["waist"] = measurements["chest"] * 0.85

    # Hip
    measurements["hip"] = dist(
        landmarks[23], landmarks[24]) * scale * 1.3

    # Arm length
    arm = dist(landmarks[11], landmarks[13]) + dist(landmarks[13], landmarks[15])
    measurements["arm_length"] = arm * scale

    # Neck (estimated)
    measurements["neck"] = measurements["shoulder_width"] * 0.37

    # Inseam
    inseam = dist(landmarks[23], landmarks[29])
    measurements["inseam"] = inseam * scale

    measurements["height"] = real_height_cm

    return measurements
