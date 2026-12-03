import cv2
import numpy as np
from pathlib import Path

# Load face detection model
detector = cv2.FaceDetectorYN.create(
    "models/face_detection_yunet_2023mar.onnx",
    "",
    (320, 320),
    score_threshold=0.8
)

# Load face recognition model
recognizer = cv2.FaceRecognizerSF.create(
    "models/face_recognition_sface_2021dec.onnx",
    ""
)

# Load enrolled face embeddings
database_path = Path("private_data/known_face.npy")

if not database_path.exists():
    print("No enrolled face found.")
    print("Run enroll_face.py first.")
    raise SystemExit

known_faces = np.load(database_path, allow_pickle=False)

# Initial experimental recognition threshold
THRESHOLD = 0.5

# Open camera
camera = cv2.VideoCapture(0)

try:
    if not camera.isOpened():
        print("Could not open the camera.")
    else:
        print("Smart Doorbell started.")
        print("Known face samples:", len(known_faces))
        print("Press Q to quit.")

        while True:
            success, frame = camera.read()

            if not success:
                print("Could not read a camera frame.")
                break

            height, width = frame.shape[:2]
            detector.setInputSize((width, height))

            _, faces = detector.detect(frame)

            display = frame.copy()

            if faces is not None:
                for face in faces:

                    # Generate face embedding
                    aligned = recognizer.alignCrop(frame, face)
                    embedding = recognizer.feature(aligned)

                    # Compare against all enrolled samples
                    scores = []

                    for known in known_faces:
                        score = recognizer.match(
                            known.reshape(1, -1),
                            embedding,
                            cv2.FaceRecognizerSF_FR_COSINE
                        )
                        scores.append(score)

                    best_score = max(scores)

                    # Classify visitor
                    if best_score >= THRESHOLD:
                        label = "Known"
                        color = (0, 255, 0)
                    else:
                        label = "Unknown"
                        color = (0, 0, 255)

                    x, y, w, h = map(int, face[:4])

                    cv2.rectangle(
                        display,
                        (x, y),
                        (x + w, y + h),
                        color,
                        2
                    )

                    cv2.putText(
                        display,
                        f"{label}: {best_score:.2f}",
                        (x, max(20, y - 10)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        color,
                        2
                    )

            cv2.imshow("Offline Smart Doorbell", display)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

finally:
    camera.release()
    cv2.destroyAllWindows()