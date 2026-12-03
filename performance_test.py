import cv2
import numpy as np
import time

# Load YuNet face detector
detector = cv2.FaceDetectorYN.create(
    "models/face_detection_yunet_2023mar.onnx",
    "",
    (320, 320),
    score_threshold=0.8
)

# Load SFace recognizer
recognizer = cv2.FaceRecognizerSF.create(
    "models/face_recognition_sface_2021dec.onnx",
    ""
)

# Load enrolled face embeddings
known_faces = np.load(
    "private_data/known_face.npy",
    allow_pickle=False
)

THRESHOLD = 0.5
TEST_DURATION = 30

detection_times = []
recognition_times = []
processing_times = []

frame_count = 0

camera = cv2.VideoCapture(0)

try:
    if not camera.isOpened():
        print("Could not open the camera.")
    else:
        print("Performance test started.")
        print("Look at the camera for 30 seconds.")
        print("Press Q to stop early.")

        start_time = time.perf_counter()

        while time.perf_counter() - start_time < TEST_DURATION:

            success, frame = camera.read()

            if not success:
                break

            frame_start = time.perf_counter()

            height, width = frame.shape[:2]
            detector.setInputSize((width, height))

            # Measure face detection time
            detection_start = time.perf_counter()

            _, faces = detector.detect(frame)

            detection_times.append(
                time.perf_counter() - detection_start
            )

            display = frame.copy()

            if faces is not None:
                for face in faces:

                    # Measure face recognition time
                    recognition_start = time.perf_counter()

                    aligned = recognizer.alignCrop(frame, face)
                    embedding = recognizer.feature(aligned)

                    scores = [
                        recognizer.match(
                            known.reshape(1, -1),
                            embedding,
                            cv2.FaceRecognizerSF_FR_COSINE
                        )
                        for known in known_faces
                    ]

                    best_score = max(scores)

                    recognition_times.append(
                        time.perf_counter() - recognition_start
                    )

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

            processing_times.append(
                time.perf_counter() - frame_start
            )

            frame_count += 1

            cv2.imshow("Doorbell Performance Test", display)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        elapsed = time.perf_counter() - start_time

        print("\n===== PERFORMANCE RESULTS =====")
        print(f"Test duration: {elapsed:.2f} seconds")
        print(f"Total frames: {frame_count}")
        print(f"Average FPS: {frame_count / elapsed:.2f}")

        if detection_times:
            print(
                f"Average detection time: "
                f"{np.mean(detection_times) * 1000:.2f} ms"
            )

        if recognition_times:
            print(
                f"Average recognition time: "
                f"{np.mean(recognition_times) * 1000:.2f} ms"
            )

        if processing_times:
            print(
                f"Average frame processing time: "
                f"{np.mean(processing_times) * 1000:.2f} ms"
            )

        print(f"Faces processed: {len(recognition_times)}")
        print("================================")

finally:
    camera.release()
    cv2.destroyAllWindows()