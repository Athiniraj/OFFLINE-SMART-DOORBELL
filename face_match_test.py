import cv2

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

camera = cv2.VideoCapture(0)
reference = None

try:
    if not camera.isOpened():
        print("Could not open the camera.")
    else:
        print("E = capture reference, M = compare, Q = quit")

        while True:
            success, frame = camera.read()

            if not success:
                print("Could not read a camera frame.")
                break

            height, width = frame.shape[:2]
            detector.setInputSize((width, height))
            _, faces = detector.detect(frame)

            cv2.imshow("Smart Doorbell - Face Match Test", frame)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break

            if key not in (ord("e"), ord("m")):
                continue

            if key == ord("m") and reference is None:
                print("Press E to capture a reference first.")
                continue

            if faces is None or len(faces) != 1:
                print("Please show exactly one face and try again.")
                continue

            aligned = recognizer.alignCrop(frame, faces[0])
            embedding = recognizer.feature(aligned)

            if key == ord("e"):
                reference = embedding.copy()
                print("Reference captured in memory.")

            elif key == ord("m"):
                score = recognizer.match(
                    reference,
                    embedding,
                    cv2.FaceRecognizerSF_FR_COSINE
                )
                print(f"Cosine similarity: {score:.3f}")

finally:
    camera.release()
    cv2.destroyAllWindows()