# Performance results - pi-stationary

## Experimental setup

- Platform: Raspberry Pi 4 Model B Rev 1.1
- Python 3.13.5, OpenCV 4.12.0
- Camera source: /dev/video0
- Frame size: 1280x720, processed at 640x360
- Face detector: YuNet; face recognizer: SFace
- Enrolled people: 2 (10 embeddings)
- Cosine similarity threshold: 0.5
- Test duration: 30 seconds

## Results

| Metric | Value |
|---|---:|
| Test duration (s) | 30.06 |
| Total frames | 208 |
| Average FPS | 6.92 |
| Average detection time (ms) | 59.23 |
| 95th percentile detection time (ms) | 59.85 |
| Average recognition time (ms) | 67.34 |
| 95th percentile recognition time (ms) | 67.15 |
| Average frame processing time (ms) | 126.60 |
| 95th percentile frame processing time (ms) | 126.89 |
| Frames with a face | 208 |
| Faces processed | 208 |
| Peak memory (MB) | 172 |
| CPU temperature start / end (C) | 37.5 / 47.7 |
| Pi throttling flags (0x0 = none) | 0x0 |
