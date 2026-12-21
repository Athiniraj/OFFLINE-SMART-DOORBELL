# Performance results - pi-moving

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
| Total frames | 228 |
| Average FPS | 7.59 |
| Average detection time (ms) | 59.28 |
| 95th percentile detection time (ms) | 59.93 |
| Average recognition time (ms) | 66.64 |
| 95th percentile recognition time (ms) | 66.70 |
| Average frame processing time (ms) | 114.84 |
| 95th percentile frame processing time (ms) | 126.33 |
| Frames with a face | 190 |
| Faces processed | 190 |
| Peak memory (MB) | 172 |
| CPU temperature start / end (C) | 38.0 / 48.7 |
| Pi throttling flags (0x0 = none) | 0x0 |
