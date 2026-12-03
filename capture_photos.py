import cv2
from pathlib import Path

save_dir = Path("private_data/face_photos")
save_dir.mkdir(parents=True, exist_ok=True)

TOTAL_PHOTOS = 15
count = 0

camera = cv2.VideoCapture(0)

try:
    if not camera.isOpened():
        print("Could not open camera.")
    else:
        print("Press C to capture a photo.")
        print("Press Q to quit.")

        while count < TOTAL_PHOTOS:
            success, frame = camera.read()

            if not success:
                print("Could not read camera frame.")
                break

            display = frame.copy()

            cv2.putText(
                display,
                f"Photos: {count}/{TOTAL_PHOTOS}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            cv2.imshow("Face Photo Capture", display)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("c"):
                filename = save_dir / f"photo_{count + 1:02d}.jpg"

                if filename.exists():
                    print(f"File already exists: {filename}")
                    break

                if cv2.imwrite(str(filename), frame):
                    count += 1
                    print(f"Saved: {filename}")
                else:
                    print("Could not save photo.")

            elif key == ord("q"):
                break

finally:
    camera.release()
    cv2.destroyAllWindows()

print(f"Total new photos captured: {count}")