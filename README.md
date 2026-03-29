# Object Detection and Tracking System

A real-time object detection and tracking system using **OpenCV** and **YOLOv8** (with built-in **BoTSORT** tracking).

## Features

- **Real-time Video Input**: Works with webcams or video files.
- **YOLO Detection**: Uses the fast `yolov8n.pt` model for object class identification.
- **Improved Tracking**: Uses the **BoTSORT** algorithm for persistent tracking IDs across frames.
- **Visual Feedback**: Real-time display with bounding boxes, labels, and unique track IDs.

## How to Run

1.  **Install Requirements**:
    ```bash
    pip install ultralytics opencv-python
    ```
2.  **Execute the Script**:
    ```bash
    python detect_track.py
    ```
3.  **Exit**: Press **'q'** to quit the application window.

## Usage Tip

> [!TIP]
> To track a specific video file instead of the webcam, change `source = 0` in `detect_track.py` to `source = "your_video.mp4"`.

## Project Structure

- `detect_track.py`: The main detection and tracking script.
- `.gitignore`: Excludes large binary model files from the repository.
- `README.md`: Project documentation.
