# Offline Smart Doorbell – Performance Evaluation

## Experimental Setup

- Platform: Windows laptop
- Camera: Built-in webcam
- Face detector: YuNet
- Face recognizer: SFace
- Enrolled face embeddings: 5
- Cosine similarity threshold: 0.5
- Test duration: 30 seconds per experiment

## Performance Results

| Metric | Moving | Stationary |
|---|---:|---:|
| Test duration (s) | 30.01 | 30.00 |
| Total frames | 753 | 827 |
| Average FPS | 25.09 | 27.56 |
| Average detection time (ms) | 17.95 | 14.93 |
| Average recognition time (ms) | 11.15 | 9.70 |
| Average frame processing time (ms) | 26.93 | 24.86 |
| Faces processed | 590 | 827 |

## Observations

The system achieved 25.09 FPS when the user frequently changed position and 27.56 FPS when the user remained stationary. The stationary test showed lower detection and recognition latency.

Movement and changes in face orientation may have contributed to missed face detections. Further experiments are needed to confirm this.

## Offline Verification

The smart doorbell was successfully tested on the laptop with Wi-Fi disabled. Face detection, embedding generation and face recognition continued to operate locally without an internet connection.

## Pending Evaluation

- Different-person recognition testing
- Recognition accuracy and threshold validation
- Raspberry Pi deployment
- Raspberry Pi performance benchmarking
- Comparison between laptop and Raspberry Pi performance

These results represent preliminary laptop experiments, not final embedded-device performance.