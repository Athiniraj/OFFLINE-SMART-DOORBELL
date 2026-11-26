import cv2

camera = cv2.VideoCapture(0)

try:
    if not camera.isOpened():
        print("Could not open the camera.")
    else:
        print("Camera opened. Press Q to close.")

        while True:
            success, frame = camera.read()

            if not success:
                print("Could not read a camera frame.")
                break

            cv2.imshow("Smart Doorbell - Camera Test", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
finally:
    camera.release()
    cv2.destroyAllWindows()