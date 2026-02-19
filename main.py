import cv2
import face_recognition
import dlib
import pickle
import numpy as np
import logging
import os
from utils.attendance import mark_attendance
from utils.anti_spoofing import BlinkDetector

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    logger.info("Starting Attendance System...")
    
    # Load encodings
    encoding_file = "encodings.p"
    if not os.path.isfile(encoding_file):
        logger.error("Encodings file not found. Run python -m utils.encoder first.")
        return

    try:
        with open(encoding_file, "rb") as f:
            data = pickle.load(f)
        known_encodings = data["encodings"]
        known_names = data["names"]
    except Exception as e:
        logger.error(f"Failed to load {encoding_file}: {e}")
        return
    
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        logger.error("Could not open webcam.")
        return

    print("System active. Press 'q' to quit.")

    while True:
        ret, frame = video_capture.read()
        if not ret: break

        # Face Recognition needs RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Resize for speed
        small_frame = cv2.resize(rgb_frame, (0, 0), fx=0.25, fy=0.25)
        
        # Ensure correct type for dlib
        small_frame = np.ascontiguousarray(small_frame.astype(np.uint8))

        try:
            # Model "hog" is faster and more common on Windows
            face_locations = face_recognition.face_locations(small_frame, model="hog")
            face_encodings = face_recognition.face_encodings(small_frame, face_locations)

            for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
                matches = face_recognition.compare_faces(known_encodings, face_encoding)
                name = "Unknown"

                if len(known_encodings) > 0:
                    face_distances = face_recognition.face_distance(known_encodings, face_encoding)
                    best_match_index = np.argmin(face_distances)
                    if matches[best_match_index]:
                        name = known_names[best_match_index]
                        mark_attendance(name)

                # Scale back up
                top *= 4; right *= 4; bottom *= 4; left *= 4
                color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                # Note: Draw on 'frame' (BGR)
                cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
                cv2.putText(frame, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        except Exception as e:
            pass

        cv2.imshow('Attendance System', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
