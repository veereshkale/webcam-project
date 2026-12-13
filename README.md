# Webcam Image Face Detector

A local Python OpenCV application that loads an image and detects faces.

## Features
- Command-line image path
- Optional custom Haar Cascade path
- Detected-face count
- Image loading error handling

## Technologies
Python and OpenCV.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python webcam.py path/to/image.jpg
```

The application opens a local desktop window to display the annotated image. No camera or microphone permission is needed; provide a readable local image file.

## Screenshot

Not included: a genuine annotated-output screenshot requires a sample image and a local OpenCV GUI session.
