import cv2
import numpy as np
from pathlib import Path

detector = cv2.FaceDetectorYN.create(
    "models/face_detection_yunet_2023mar.onnx",
    "",
    (320, 320),
    score_threshold=0.8
)

recognizer = cv2.FaceRecognizerSF.create(
    "models/face_recognition_sface_2021dec.onnx",
    ""
)

save_dir = Path("private_data")
save_dir.mkdir(exist_ok=True)

camera = cv2.VideoCapture(0)

embeddings = []
required_samples = 5

try:
    if not camera.isOpened():
        print("Could not open the camera.")
    else:
        print("Press E to capture a sample.")
        print("Press Q to quit.")

        while len(embeddings) < required_samples:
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
                    x, y, w, h = map(int, face[:4])
                    cv2.rectangle(
                        display, (x, y), (x+w, y+h),
                        (0, 255, 0), 2
                    )

            cv2.imshow("Smart Doorbell - Enrollment", display)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break

            if key == ord("e"):
                if faces is None or len(faces) != 1:
                    print("Please show exactly one face.")
                    continue

                aligned = recognizer.alignCrop(frame, faces[0])
                embedding = recognizer.feature(aligned)

                embeddings.append(embedding.copy())

                print(
                    f"Sample {len(embeddings)}/{required_samples} captured."
                )

        if len(embeddings) == required_samples:
            database = np.vstack(embeddings)

            np.save(save_dir / "known_face.npy", database)

            print("Enrollment successful!")
            print("Database shape:", database.shape)
            print("Saved to private_data/known_face.npy")
        else:
            print("Enrollment incomplete. Nothing saved.")

finally:
    camera.release()
    cv2.destroyAllWindows()