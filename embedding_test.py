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

try:
    if not camera.isOpened():
        print("Could not open the camera.")
    else:
        print("Look at the camera. Press E to test or Q to quit.")

        while True:
            success, frame = camera.read()

            if not success:
                print("Could not read a camera frame.")
                break

            height, width = frame.shape[:2]
            detector.setInputSize((width, height))
            _, faces = detector.detect(frame)

            cv2.imshow("Smart Doorbell - Embedding Test", frame)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break

            if key == ord("e"):
                if faces is None or len(faces) != 1:
                    print("Please show exactly one face and try again.")
                    continue

                aligned_face = recognizer.alignCrop(frame, faces[0])
                embedding = recognizer.feature(aligned_face)

                print("Embedding generated!")
                print("Embedding shape:", embedding.shape)
                break
finally:
    camera.release()
    cv2.destroyAllWindows()