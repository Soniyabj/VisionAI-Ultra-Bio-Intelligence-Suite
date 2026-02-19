from scipy.spatial import distance as dist
import numpy as np
import cv2
import logging

logger = logging.getLogger(__name__)

def eye_aspect_ratio(eye):
    """
    Computes the Eye Aspect Ratio (EAR) for blink detection.
    """
    # Compute distances between vertical eye landmarks
    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])
    # Compute distance between horizontal eye landmarks
    C = dist.euclidean(eye[0], eye[3])
    # EAR formula
    ear = (A + B) / (2.0 * C)
    return ear

class BlinkDetector:
    def __init__(self, ear_threshold=0.2, consecutive_frames=3):
        self.ear_threshold = ear_threshold
        self.consecutive_frames = consecutive_frames
        self.counter = 0
        self.blink_count = 0

    def check_blink(self, left_eye, right_eye):
        """
        Processes eye landmarks to detect a blink.
        Returns True if a blink is detected.
        """
        left_ear = eye_aspect_ratio(left_eye)
        right_ear = eye_aspect_ratio(right_eye)
        avg_ear = (left_ear + right_ear) / 2.0

        if avg_ear < self.ear_threshold:
            self.counter += 1
        else:
            if self.counter >= self.consecutive_frames:
                self.blink_count += 1
                logger.info("Blink detected!")
                self.counter = 0
                return True
            self.counter = 0
        return False
