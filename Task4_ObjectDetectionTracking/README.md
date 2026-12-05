# CodeAlpha Object Detection and Tracking

Real-time object detection and tracking using YOLOv8 and Deep SORT.

## Features
- Webcam or video file input (OpenCV)
- Object detection with pre-trained YOLOv8
- Multi-object tracking with Deep SORT
- Bounding boxes with class labels and tracking IDs
- Optional saving of the output video

## Tech Stack
Python, OpenCV, Ultralytics YOLOv8, deep-sort-realtime

## How to run
pip install -r requirements.txt
python track.py   (press q to quit)

## Limitations
The small YOLOv8 model is fast but can misclassify some objects. A larger model (yolov8m) improves accuracy at the cost of speed.