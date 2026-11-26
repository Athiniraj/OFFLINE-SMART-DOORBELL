import cv2

detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

camera = cv2.VideoCapture(0)

try:
    if detector.empty():
        print("Could not load the face detector.")
    elif not camera.isOpened():
        print("Could not open the camera.")
    else:
        print("Face detection started. Press Q to close.")

        while True:
            success, frame = camera.read()

            if not success:
                print("Could not read a camera frame.")
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            faces = detector.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(60, 60)
            )

            for x, y, w, h in faces:
                cv2.rectangle(
                    frame, (x, y), (x + w, y + h),
                    (0, 255, 0), 2
                )

            cv2.imshow("Smart Doorbell - Face Detection", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
finally:
    camera.release()
    cv2.destroyAllWindows()