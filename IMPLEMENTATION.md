# Intelligent but Offline Smart Doorbell

## EC-ENG 635 – Course Project

### Project Overview

This project implements an intelligent smart doorbell
that detects and recognizes faces locally without
requiring an internet connection or cloud services.

The system identifies enrolled individuals as Known
and unfamiliar individuals as Unknown using stored
face embeddings and cosine similarity.

### Technologies Used

- Python
- OpenCV
- NumPy
- YuNet CNN face detector
- SFace CNN face recognizer
- Raspberry Pi (target platform)
- Camera

### System Workflow

1. Capture live video from the camera.
2. Detect faces using YuNet.
3. Align detected faces.
4. Generate 128-dimensional face embeddings using SFace.
5. Compare embeddings with locally enrolled faces.
6. Classify each detected face as Known or Unknown.
7. Display the classification and similarity score.

### Installation on Windows

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Install the required packages:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Download the pretrained models:

```powershell
.\.venv\Scripts\python.exe download_models.py
```

### Face Enrollment

Run:

```powershell
.\.venv\Scripts\python.exe enroll_face.py
```

Press E to capture five face samples from different
positions. The embeddings are stored locally in
private_data/known_face.npy.

### Run the Smart Doorbell

```powershell
.\.venv\Scripts\python.exe smart_doorbell.py
```

- Green rectangle: Known person
- Red rectangle: Unknown person
- Press Q to exit

The current experimental cosine similarity threshold
is 0.5.

### Performance Testing

```powershell
.\.venv\Scripts\python.exe performance_test.py
```

The program measures FPS, face detection latency,
face recognition latency and frame processing time.

### Preliminary Laptop Results

| Metric | Moving | Stationary |
|---|---:|---:|
| Average FPS | 25.09 | 27.56 |
| Detection time (ms) | 17.95 | 14.93 |
| Recognition time (ms) | 11.15 | 9.70 |
| Frame processing time (ms) | 26.93 | 24.86 |

Additional results are available in performance_results.md.

### Offline Operation and Privacy

Internet access is required for initial dependency
installation and model downloads.

After setup, face detection and recognition operate
locally without internet access.

Personal face embeddings are excluded from GitHub
using .gitignore.

### Pretrained Model Sources

YuNet and SFace are obtained from OpenCV Zoo:

https://github.com/opencv/opencv_zoo

### Current Project Status

- Laptop prototype implemented
- Known-person recognition tested
- Offline laptop operation verified
- Preliminary performance evaluation completed
- Different-person testing pending
- Raspberry Pi deployment and evaluation pending