import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose

def get_landmarks(image):
    with mp_pose.Pose(static_image_mode=True) as pose:
        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb)

        if not results.pose_landmarks:
            return None

        return results.pose_landmarks.landmark
