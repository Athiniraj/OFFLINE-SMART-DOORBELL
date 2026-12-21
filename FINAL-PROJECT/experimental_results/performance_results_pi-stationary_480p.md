# Performance results - pi-stationary-480p

## Experimental setup

- Platform: Raspberry Pi 4 Model B Rev 1.1
- Python 3.13.5, OpenCV 4.12.0
- Camera source: /dev/video0
- Frame size: 640x480, processed at 640x480
- Face detector: YuNet; face recognizer: SFace
- Enrolled people: 2 (10 embeddings)
- Cosine similarity threshold: 0.5
- Test duration: 30 seconds

## Results

| Metric | Value |
|---|---:|
| Test duration (s) | 30.04 |
| Total frames | 205 |
| Average FPS | 6.82 |
| Average detection time (ms) | 72.53 |
| 95th percentile detection time (ms) | 73.03 |
| Average recognition time (ms) | 66.16 |
| 95th percentile recognition time (ms) | 65.94 |
| Average frame processing time (ms) | 138.71 |
| 95th percentile frame processing time (ms) | 139.18 |
| Frames with a face | 205 |
| Faces processed | 205 |
| Peak memory (MB) | 165 |
| CPU temperature start / end (C) | 39.4 / 50.6 |
| Pi throttling flags (0x0 = none) | 0x0 |
