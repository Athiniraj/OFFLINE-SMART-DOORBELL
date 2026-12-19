\# An Intelligent but Offline Smart Doorbell



\*\*ECE 635 – Final Project - Fall 2026\*\*  



\*\*Team Members:\*\*

\- Athiniraj Karthigairaj

\- Kyle Cupertino



\## About the Project



The idea behind this project was to build a smart doorbell that can recognize people without depending on the internet or any cloud services. Most commercial smart doorbells rely on cloud processing for some of their intelligent features, which can introduce privacy concerns and make those features dependent on network availability.



We wanted to see whether face detection and recognition could be performed directly on a relatively low-cost device like a Raspberry Pi.



We first developed and tested the system on a Windows laptop using its built-in webcam. After getting the basic face detection and recognition pipeline working, we extended the implementation to support multiple people, different camera sources, visitor logging, and Raspberry Pi deployment.



\## What Our System Does



\- Detects faces in real time using a camera.

\- Recognizes previously enrolled individuals.

\- Classifies unfamiliar people as unknown visitors.

\- Supports enrollment of multiple people.

\- Captures and saves visitor images locally.

\- Records visitor events in a CSV file.

\- Runs on both a laptop and a Raspberry Pi.

\- Performs recognition without requiring internet access.

\- Measures processing latency and frame rate for performance evaluation.



\## How It Works



We used two pretrained models from the OpenCV Zoo: YuNet for face detection and SFace for face recognition. We chose these models because they are relatively lightweight and can run on a CPU without requiring a dedicated GPU.



The overall workflow of our system is shown below.



```text

Camera Input

&#x20;    |

&#x20;    v

Frame Capture and Resizing

&#x20;    |

&#x20;    v

YuNet Face Detection

&#x20;    |

&#x20;    v

Face Alignment and Cropping

&#x20;    |

&#x20;    v

SFace Feature Extraction

&#x20;    |

&#x20;    v

128-Dimensional Face Embedding

&#x20;    |

&#x20;    v

Cosine Similarity Comparison

&#x20;    |

&#x20;    v

Known or Unknown Visitor

&#x20;    |

&#x20;    v

Snapshot and Event Logging

```



\### Face Detection



The first step is to find faces in each camera frame. We used YuNet for this because it provides both face bounding boxes and facial landmarks.



To reduce the processing time, we resize frames wider than 640 pixels before passing them to the detector. However, we use the original-resolution frame for face alignment and cropping so that we do not unnecessarily lose facial details during recognition.



\### Face Enrollment



Before running the doorbell, we need to enroll the people that the system should recognize.



During enrollment, the system captures five face samples by default. We slightly change the head position between samples so that the stored embeddings represent more than just one facial angle.



SFace converts each face into a 128-dimensional feature vector. These vectors are saved locally as NumPy files and are later used for recognition.



For example, enrolling one person with five samples produces an embedding database with a shape of (5, 128).



\### Face Recognition



When a new face is detected, SFace generates an embedding for that face. We compare this embedding with the stored embeddings using cosine similarity.



```text

Cosine Similarity = (A · B) / (||A|| × ||B||)

```



We use the highest similarity score among the enrolled samples to determine the identity of the visitor.



The default threshold is 0.50.



\- Score >= 0.50: Known visitor.

\- Score < 0.50: Unknown visitor.



The threshold can also be changed through the command line.



\### Visitor Detection and Logging



One issue with recognizing faces continuously is that the prediction can change between consecutive frames. Saving an image every time a face is detected would also create many unnecessary files.



To handle this, we require the same primary visitor classification to appear for three consecutive frames before recording an event.



Once an event is recorded, the system saves a snapshot and adds the visitor information to a CSV file. The system resets after no visitor has been visible for three seconds.



The application can detect and label multiple faces in a frame, while the largest detected face is used to determine the primary visitor event.



\## Tools and Technologies



| Tool / Technology | How We Used It |

|---|---|

| Python | Main implementation |

| OpenCV | Camera input, image processing and inference |

| NumPy | Face embeddings and similarity calculation |

| YuNet | Face detection |

| SFace | Face recognition |

| ONNX | Pretrained model format |

| Raspberry Pi | Edge device deployment |

| GitHub | Project development and version control |



\## Project Files



```text

FINAL-PROJECT/

├── README.md

├── README\_FINAL.md

├── camera\_test.py

├── capture\_test\_photos.py

├── doorbell\_common.py

├── download\_models.py

├── enroll\_face.py

├── smart\_doorbell.py

├── performance\_test.py

├── performance\_results.md

├── requirements.txt

├── MODEL\_LICENSES.md

├── .gitattributes

└── .gitignore

```



The original README contains our initial project proposal. This README documents the completed implementation and experimental results.



| File | Description |

|---|---|

| camera\_test.py | Used to check camera functionality |

| capture\_test\_photos.py | Used to collect test photographs |

| doorbell\_common.py | Contains shared functions used by the other programs |

| download\_models.py | Downloads the required pretrained models |

| enroll\_face.py | Enrolls known individuals |

| smart\_doorbell.py | Main doorbell application |

| performance\_test.py | Measures FPS and processing latency |

| performance\_results.md | Contains earlier performance measurements |

| requirements.txt | Required Python packages |

| MODEL\_LICENSES.md | Licensing information for the models |



\## Installation and Setup



\### 1. Clone the Repository



```bash

git clone https://github.com/Athiniraj/OFFLINE-SMART-DOORBELL.git

cd OFFLINE-SMART-DOORBELL/FINAL-PROJECT

```



\### 2. Windows Setup



We used Python 3.11.7 and OpenCV 4.12.0 for the laptop implementation.



Create a virtual environment:



```powershell

python -m venv .venv

```



Activate the environment:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



Install the required packages:



```powershell

python -m pip install -r requirements.txt

```



Download the pretrained models:



```powershell

python download\_models.py

```



The following two model files will be downloaded into the models directory:



```text

models/

├── face\_detection\_yunet\_2023mar.onnx

└── face\_recognition\_sface\_2021dec.onnx

```



Internet access is needed for the initial package installation and model downloads. After this setup, the application can run offline with a local camera.



\### 3. Raspberry Pi Setup



Install the required system packages:



```bash

sudo apt update

sudo apt install -y python3-venv git

```



Create and activate a virtual environment:



```bash

python3 -m venv .venv

source .venv/bin/activate

```



For headless operation, install OpenCV and NumPy:



```bash

pip install opencv-python-headless==4.12.0.88 numpy

```



Download the models:



```bash

python download\_models.py

```



The exact package installation may depend on the Raspberry Pi OS and Python version being used.



\## Running the System



\### Step 1: Test the Camera



Before running the recognition program, check whether the camera is working.



```bash

python camera\_test.py

```



On the Raspberry Pi, available camera devices can be checked using:



```bash

python camera\_test.py --list

```



\### Step 2: Enroll a Person



Run the enrollment program:



```bash

python enroll\_face.py --name person1

```



Press E to capture each sample. By default, the program collects five samples.



To enroll another person:



```bash

python enroll\_face.py --name person2

```



For automatic enrollment on the Raspberry Pi:



```bash

python enroll\_face.py --name person1 --auto --source /dev/video0 --cam-size 1280x720

```



The system also supports enrollment using existing photographs:



```bash

python enroll\_face.py --name person1 --photos photos/

```



The generated embeddings are stored in:



```text

private\_data/faces/

```



\### Step 3: Start the Smart Doorbell



For the laptop webcam:



```bash

python smart\_doorbell.py

```



For the Raspberry Pi with a USB camera:



```bash

python smart\_doorbell.py --source /dev/video0 --cam-size 1280x720 --headless

```



When running with a display, known visitors are shown with green bounding boxes and unknown visitors are shown with red bounding boxes.



The program can be stopped by pressing Q in the display window or Ctrl+C in the terminal.



\### Changing the Recognition Threshold



The default threshold is 0.50, but it can be changed without modifying the source code.



```bash

python smart\_doorbell.py --threshold 0.55

```



Some other configurable parameters are listed below.



| Parameter | Default |

|---|---:|

| Recognition threshold | 0.50 |

| Detection confidence | 0.80 |

| Maximum detection frame width | 640 |

| Stable recognition frames | 3 |

| Visitor absence time | 3 seconds |

| Camera timeout | 60 seconds |



\## Visitor Logs and Local Storage



The system stores visitor information locally instead of sending it to an external server.



The generated files are organized as follows:



```text

private\_data/

├── faces/

├── captures/

└── doorbell\_log.csv

```



The CSV file records the timestamp, recognition result, person name, similarity score, number of detected faces, and snapshot filename.



Snapshots can also be disabled if they are not required.



```bash

python smart\_doorbell.py --no-capture

```



\## Performance Evaluation



After getting the system working, we wanted to understand how much processing time was required for face detection and recognition, especially when moving from a laptop to a Raspberry Pi.



We measured the following:



\- Average frames per second (FPS).

\- Average face detection time.

\- Average face recognition time.

\- Average frame processing time.

\- 95th percentile processing latency.

\- Raspberry Pi temperature and throttling status.

\- Memory usage where supported.



The performance testing script allows us to run the same general recognition pipeline under different experimental conditions.



For the laptop:



```bash

python performance\_test.py --label laptop\_stationary --seconds 30

```



For the Raspberry Pi:



```bash

python performance\_test.py --label pi\_stationary --source /dev/video0 --cam-size 1280x720 --headless --seconds 30

```



The results are printed in the terminal and saved to a Markdown file for later comparison.



\### Laptop Results



We performed two 30-second performance tests on the Windows laptop.



| Metric | Run 1 | Run 2 |

|---|---:|---:|

| Average FPS | 25.09 | 27.56 |

| Average detection time (ms) | 17.95 | 14.93 |

| Average recognition time (ms) | 11.15 | 9.70 |



The laptop was able to process approximately 25–28 frames per second during these tests. This showed that the selected models were lightweight enough to provide near-real-time recognition on the laptop CPU.



\### Raspberry Pi Results



We evaluated the Raspberry Pi under stationary and moving conditions. We also tested a lower camera resolution to understand how changing the input resolution affected performance.



| Metric | Stationary 720p | Moving 720p | Stationary 480p |

|---|---:|---:|---:|

| Average FPS | 6.92 | 7.59 | 6.82 |

| Detection time (ms) | 59.23 | 59.28 | 72.53 |

| Recognition time (ms) | 67.34 | 66.64 | 66.16 |

| Frame processing time (ms) | 126.60 | 114.84 | 138.71 |



The Raspberry Pi was slower than the laptop, which was expected because of its more limited processing resources.



One interesting observation was that reducing the camera resolution to 480p did not improve the frame rate in our experiment. The detection input dimensions and the number of faces being processed also affect the overall performance, so camera resolution alone does not determine the processing speed.



The Raspberry Pi reported no throttling during these tests.



\### Laptop and Raspberry Pi Comparison



| Metric | Laptop (Run 2) | Raspberry Pi (Stationary) |

|---|---:|---:|

| Average FPS | 27.56 | 6.92 |

| Detection time (ms) | 14.93 | 59.23 |

| Recognition time (ms) | 9.70 | 67.34 |



Although the Raspberry Pi achieved a lower frame rate, approximately seven frames per second was sufficient to demonstrate the intended visitor recognition functionality.



Unlike a video streaming application, the doorbell does not necessarily need to process 30 frames every second. It mainly needs to recognize a visitor within a reasonable amount of time and record the event.



These measurements are from our project experiments and should not be considered a controlled hardware benchmark, since the camera and operating conditions were not identical across platforms.



\## Recognition Accuracy



We also evaluated the recognition system using known and unknown face photographs.



The purpose of this experiment was to check whether the selected cosine similarity threshold could distinguish enrolled individuals from unfamiliar people.



| Evaluation | Result |

|---|---:|

| Known photographs correctly recognized | 22 out of 23 |

| Known recognition rate | 95.65% |

| Known photographs incorrectly rejected | 1 |

| Unknown photographs correctly rejected | 12 out of 12 |

| Unknown photographs incorrectly accepted | 0 |



The system performed well on our small test dataset using the selected threshold of 0.50.



However, the dataset was limited, and these results do not mean that the system will achieve the same accuracy for every person or under every lighting condition. More extensive testing would be needed to evaluate its reliability in real-world situations.



The separate threshold evaluation script used during development is not included in the current repository snapshot.



\## Design Decisions and Trade-offs



During the project, we had to make several decisions regarding processing speed, recognition accuracy, and hardware limitations.



\*\*Local processing:\*\* We decided to perform all recognition locally to avoid depending on cloud services. The main disadvantage is that the available computing resources are limited by the device.



\*\*Lightweight models:\*\* Instead of training a large recognition model from scratch, we used pretrained YuNet and SFace models. This reduced development time and allowed us to focus on system integration and performance evaluation.



\*\*Frame resizing:\*\* We reduced the detection frame width to improve processing speed. The trade-off is that smaller or more distant faces may become harder to detect.



\*\*Multiple enrollment samples:\*\* We collected several samples for each enrolled person instead of relying on a single photograph. This helps account for small changes in facial position and appearance.



\*\*Recognition stabilization:\*\* Requiring three consecutive matching classifications reduces unstable visitor events, but it also introduces a small additional delay.



\*\*Headless operation:\*\* Running the Raspberry Pi without a graphical display allows the application to operate without a monitor and avoids unnecessary display processing.



\## Offline Operation and Privacy



One of the main goals of our project was to make sure the recognition pipeline did not depend on an internet connection.



Once the required models and packages are installed, the face detection, feature extraction, similarity comparison, and visitor logging are all performed locally.



The application does not send facial embeddings or visitor images to a cloud server.



We also excluded the following directories from GitHub:



```text

.venv/

private\_data/

models/

\_\_pycache\_\_/

```



This prevents personal photographs, face embeddings, visitor logs, downloaded models, and unnecessary generated files from being uploaded.



The system also supports optional RTSP cameras. In that case, a network connection to the camera is required, but the recognition itself still takes place locally.



\## Team Contributions



\*\*Athiniraj Karthigairaj\*\*



Worked on the initial Windows-based implementation, model setup, webcam-based face detection and recognition, face enrollment, cosine similarity testing, and laptop performance evaluation.



\*\*Kyle Cupertino\*\*



Worked on Raspberry Pi deployment, camera integration, extensions to the recognition pipeline, and performance evaluation on the Raspberry Pi.



The final project combines our development, integration, testing, and evaluation work.



\## Challenges and Limitations



One of the main challenges was getting the recognition pipeline to work efficiently on the Raspberry Pi while maintaining reasonable recognition performance.



Camera resolution, lighting conditions, head movement, and the distance between the visitor and the camera can affect recognition.



Another limitation is that our recognition accuracy evaluation used a relatively small dataset. A larger dataset with more people and different environmental conditions would provide a better understanding of the system's reliability.



The current implementation also does not include liveness detection. Therefore, it should be considered a proof-of-concept academic project rather than a complete security system.



\## Conclusion



Through this project, we were able to develop a working smart doorbell that performs face detection and recognition locally without relying on cloud services.



We successfully implemented the recognition pipeline on a Windows laptop and extended it to run on a Raspberry Pi. The laptop provided higher processing speed, while the Raspberry Pi demonstrated that the same general approach could work on a smaller edge device.



\## References



\- OpenCV Zoo: https://github.com/opencv/opencv\_zoo

\- YuNet Face Detection: https://github.com/opencv/opencv\_zoo/tree/main/models/face\_detection\_yunet

\- SFace Face Recognition: https://github.com/opencv/opencv\_zoo/tree/main/models/face\_recognition\_sface

\- OpenCV Documentation: https://docs.opencv.org/

\- Raspberry Pi Documentation: https://www.raspberrypi.com/documentation/



\---





