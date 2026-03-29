import cv2
from ultralytics import YOLO

def main():
    # 1. Load the pre-trained model (YOLOv8n is lightweight for real-time)
    # The first run will automatically download the model weights (e.g., yolov8n.pt)
    model = YOLO("yolov8n.pt")

    # 2. Set up video input
    # Use 0 for webcam or provide a path to a video file
    source = 0  # Change to "path/to/video.mp4" for a file
    
    # Optional: Open capture to handle manual frame processing if needed
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("Error: Could not open video source.")
        return

    print("Press 'q' to quit.")

    # 3 & 4. Process frames, detect, and track
    # model.track() handles detection and tracking (BoTSORT/ByteTrack)
    # persist=True maintains tracking IDs across multiple frames
    # show=True displays the output with bounding boxes, labels, and IDs
    
    # We can use the simple high-level API for a complete solution:
    # results = model.track(source=source, show=True, persist=True)
    
    # Or implement a manual loop for more control:
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break

        # Run tracking on the current frame
        # tracking="botsort.yaml" or "bytetrack.yaml"
        # persist=True is crucial for ID consistency
        results = model.track(frame, persist=True, verbose=False)

        # 5. Display the output with labels and tracking IDs
        # We can use results[0].plot() to get the annotated frame
        annotated_frame = results[0].plot()

        # Display the frame
        cv2.imshow("Object Detection and Tracking", annotated_frame)

        # Exit on 'q' press
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # Release resources
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
