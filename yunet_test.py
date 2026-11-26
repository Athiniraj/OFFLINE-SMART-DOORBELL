import cv2

detector = cv2.FaceDetectorYN.create(
    "models/face_detection_yunet_2023mar.onnx",
    "",
    (320, 320),
    score_threshold=0.8
)

camera = cv2.VideoCapture(0)

try:
    if not camera.isOpened():
        print("Could not open the camera.")
    else:
        print("YuNet started. Press Q to close.")

        while True:
            success, frame = camera.read()

            if not success:
                print("Could not read a camera frame.")
                break

            height, width = frame.shape[:2]
            detector.setInputSize((width, height))
            _, faces = detector.detect(frame)

            if faces is not None:
                for face in faces:
                    x, y, w, h = map(int, face[:4])
                    cv2.rectangle(
                        frame, (x, y), (x + w, y + h),
                        (0, 255, 0), 2
                    )

            cv2.imshow("Smart Doorbell - YuNet Test", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
finally:
    camera.release()
    cv2.destroyAllWindows()