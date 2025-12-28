import cv2
import mediapipe as mp
import math
import json
import os
from datetime import datetime
import numpy as np

class SideRaiseTracker:
    """
    Side Raise oefening tracker voor Raspberry Pi.
    Telt herhalingen wanneer de arm boven de 90 graden komt.
    """

    def __init__(self):
        # Camera en pose detection setup
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        # MediaPipe Pose setup
        self.mp_pose = mp.solutions.pose
        self.mp_draw = mp.solutions.drawing_utils
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

        # Herhalingen tracking
        self.left_reps = 0
        self.right_reps = 0
        self.left_arm_up = False
        self.right_arm_up = False

        # Training sessie data
        self.session_start = datetime.now()
        self.data_file = "training_data.json"

        # Kleuren voor display
        self.COLOR_GREEN = (0, 255, 0)
        self.COLOR_RED = (0, 0, 255)
        self.COLOR_BLUE = (255, 0, 0)
        self.COLOR_WHITE = (255, 255, 255)

    def calculate_angle(self, shoulder, elbow, hip):
        """
        Bereken de hoek tussen schouder, elleboog en heup.
        Dit geeft de arm-verheffingshoek ten opzichte van het lichaam.
        """
        # Vector van schouder naar elleboog
        vector1 = np.array([elbow[0] - shoulder[0], elbow[1] - shoulder[1]])
        # Vector van schouder naar heup
        vector2 = np.array([hip[0] - shoulder[0], hip[1] - shoulder[1]])

        # Bereken hoek met dot product
        cosine_angle = np.dot(vector1, vector2) / (np.linalg.norm(vector1) * np.linalg.norm(vector2))
        angle = np.degrees(np.arccos(np.clip(cosine_angle, -1.0, 1.0)))

        return angle

    def save_training_session(self):
        """
        Sla de training sessie op in een JSON bestand.
        """
        session_data = {
            'datum': self.session_start.strftime('%Y-%m-%d'),
            'tijd': self.session_start.strftime('%H:%M:%S'),
            'linker_arm_herhalingen': self.left_reps,
            'rechter_arm_herhalingen': self.right_reps,
            'totaal_herhalingen': self.left_reps + self.right_reps
        }

        # Lees bestaande data
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = []
        else:
            data = []

        # Voeg nieuwe sessie toe
        data.append(session_data)

        # Sla op
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=4)

        print(f"\nTraining sessie opgeslagen!")
        print(f"Linker arm: {self.left_reps} herhalingen")
        print(f"Rechter arm: {self.right_reps} herhalingen")
        print(f"Totaal: {self.left_reps + self.right_reps} herhalingen")

    def run(self):
        """
        Start de side raise tracker.
        """
        print("Side Raise Tracker gestart!")
        print("Druk op 'q' om te stoppen en de sessie op te slaan")
        print("Houd je armen boven 90 graden voor een herhaling")
        print("-" * 50)

        while self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:
                print("Kan geen frame lezen van camera")
                break

            # Flip frame horizontaal voor spiegel effect
            frame = cv2.flip(frame, 1)

            # Converteer naar RGB voor MediaPipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Detecteer pose
            results = self.pose.process(rgb_frame)

            if results.pose_landmarks:
                # Teken landmarks
                self.mp_draw.draw_landmarks(
                    frame,
                    results.pose_landmarks,
                    self.mp_pose.POSE_CONNECTIONS
                )

                # Haal landmark coördinaten op
                landmarks = results.pose_landmarks.landmark
                h, w, c = frame.shape

                # Linker arm
                left_shoulder = [
                    landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER].x * w,
                    landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER].y * h
                ]
                left_elbow = [
                    landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW].x * w,
                    landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW].y * h
                ]
                left_hip = [
                    landmarks[self.mp_pose.PoseLandmark.LEFT_HIP].x * w,
                    landmarks[self.mp_pose.PoseLandmark.LEFT_HIP].y * h
                ]

                # Rechter arm
                right_shoulder = [
                    landmarks[self.mp_pose.PoseLandmark.RIGHT_SHOULDER].x * w,
                    landmarks[self.mp_pose.PoseLandmark.RIGHT_SHOULDER].y * h
                ]
                right_elbow = [
                    landmarks[self.mp_pose.PoseLandmark.RIGHT_ELBOW].x * w,
                    landmarks[self.mp_pose.PoseLandmark.RIGHT_ELBOW].y * h
                ]
                right_hip = [
                    landmarks[self.mp_pose.PoseLandmark.RIGHT_HIP].x * w,
                    landmarks[self.mp_pose.PoseLandmark.RIGHT_HIP].y * h
                ]

                # Bereken hoeken
                left_angle = self.calculate_angle(left_shoulder, left_elbow, left_hip)
                right_angle = self.calculate_angle(right_shoulder, right_elbow, right_hip)

                # Tel herhalingen - ALLEEN boven 90 graden
                # Linker arm
                if left_angle > 90 and not self.left_arm_up:
                    self.left_reps += 1
                    self.left_arm_up = True
                elif left_angle <= 90:
                    self.left_arm_up = False

                # Rechter arm
                if right_angle > 90 and not self.right_arm_up:
                    self.right_reps += 1
                    self.right_arm_up = True
                elif right_angle <= 90:
                    self.right_arm_up = False

                # Toon hoeken op het scherm
                cv2.putText(frame, f"Linker arm: {int(left_angle)} graden",
                           (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                           self.COLOR_GREEN if left_angle > 90 else self.COLOR_RED, 2)

                cv2.putText(frame, f"Rechter arm: {int(right_angle)} graden",
                           (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                           self.COLOR_GREEN if right_angle > 90 else self.COLOR_RED, 2)

                # Toon herhalingen
                cv2.putText(frame, f"Linker herhalingen: {self.left_reps}",
                           (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                           self.COLOR_BLUE, 2)

                cv2.putText(frame, f"Rechter herhalingen: {self.right_reps}",
                           (10, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                           self.COLOR_BLUE, 2)

                # Toon totaal
                total_reps = self.left_reps + self.right_reps
                cv2.putText(frame, f"TOTAAL: {total_reps}",
                           (10, 170), cv2.FONT_HERSHEY_SIMPLEX, 1.0,
                           self.COLOR_WHITE, 3)

            # Instructies
            cv2.putText(frame, "Druk 'q' om te stoppen",
                       (10, frame.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX,
                       0.6, self.COLOR_WHITE, 2)

            # Toon frame
            cv2.imshow('Side Raise Tracker', frame)

            # Check voor 'q' toets
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        # Cleanup en save
        self.save_training_session()
        self.cap.release()
        cv2.destroyAllWindows()
        self.pose.close()

if __name__ == "__main__":
    tracker = SideRaiseTracker()
    tracker.run()
