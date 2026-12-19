from pathlib import Path
from urllib.request import urlretrieve

model_dir = Path(__file__).resolve().parent / "models"
model_dir.mkdir(exist_ok=True)

models = {
    "face_detection_yunet_2023mar.onnx": (
        "https://media.githubusercontent.com/media/opencv/"
        "opencv_zoo/main/models/face_detection_yunet/"
        "face_detection_yunet_2023mar.onnx"
    ),
    "face_recognition_sface_2021dec.onnx": (
        "https://media.githubusercontent.com/media/opencv/"
        "opencv_zoo/main/models/face_recognition_sface/"
        "face_recognition_sface_2021dec.onnx"
    )
}

for filename, url in models.items():
    path = model_dir / filename

    if path.exists():
        print(f"Already available: {filename}")
    else:
        print(f"Downloading: {filename}")

        temp_path = path.with_suffix(".tmp")
        urlretrieve(url, temp_path)
        temp_path.replace(path)

        print(f"Download completed: {filename}")

print("All required models are available.")