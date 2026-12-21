# Raspberry Pi deployment: challenges and how we resolved them

Platform: Raspberry Pi 4 Model B Rev 1.1, Python 3.13.5, OpenCV 4.12.0 (`opencv-python-headless==4.12.0.88`), Innomaker U20CAM-1080P USB camera.

| Challenge | What went wrong | How we resolved it |
| --- | --- | --- |
| Camera choice | The first camera was a Wi-Fi network camera streamed over RTSP, which depends on a network and adds setup and reconnect problems. | Switched to a USB (UVC) camera, which needs no network and suits an offline project. RTSP support stayed in the code as an option, with credentials redacted from output. |
| OpenCV could not open the camera by name | Passing `/dev/video0` as a path failed to give frames. | The code converts `/dev/videoN` to the integer index OpenCV expects, and `camera_test.py --list` shows which camera numbers work. |
| USB bandwidth | Uncompressed 720p at 30 FPS is about 55 MB/s, above the 35 to 40 MB/s USB 2.0 can practically carry. | The camera is asked for MJPEG first, then the size and frame rate. The capture buffer is set to 1 so the doorbell works on a recent frame, not an old queued one. |
| Speed on the Pi | The pipeline is much slower than on a laptop (about 7 FPS against about 27 FPS). | Detection runs on a copy at most 640 px wide, and recognition crops from the full-resolution frame. Detecting at 640x360 took 18.3% less time than at 640x480 (59.23 ms against 72.53 ms). |
| One visit gave many events | Deciding per frame made the result flicker between Known and Unknown and repeated events. | A result must hold for 3 frames in a row, and the door state clears after 3 seconds with no face, so one visit gives one event. |
| Getting onto the Pi | Setup first used a phone hotspot, then a direct Ethernet link to the ThinkPad (Arch Linux, KDE, NetworkManager). SSH did not connect at first. | Created a NetworkManager profile `pi-direct` with `ipv4.method shared` (needs dnsmasq) and brought it up with `nmcli connection up pi-direct ifname <device>`. The Pi gets a 10.42.0.x address, and we connect by that IP, not `doorbell.local`. |
| Proving it is offline | An Ethernet link in shared mode keeps the Pi on a network, so SSH working says nothing about offline use. | Ran the doorbell inside `sudo unshare -n`, which removes every network interface from the process, and checked the sandbox with `ip -br addr` and a failed ping. |
| Wrong log timestamps | The Pi has no real-time clock, so its time is wrong after a power-off without internet. | Set the clock by hand before each run with `sudo date -s "YYYY-MM-DD HH:MM"`. |
| Accuracy test had no strangers | The first run only had enrolled people, so it reported 100% and a meaningless suggested threshold of 0.24. | Removed one person's enrollment (moved to a backup folder) and used that person's photos as the stranger. The second run gave 11 of 11 known recognized and 12 of 12 strangers rejected at 0.5. |
| Test photos | We could not take photos at the demo spot. | `capture_test_photos.py` takes timed photos with the Pi camera, and the photos were taken at home. |
| Privacy of stored data | Embeddings and visitor photos are biometric data. | They live only in `private_data/`, which is kept out of Git. |
