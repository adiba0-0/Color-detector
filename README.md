# Color Detector

# Real-Time Color Detector using OpenCV

A beginner-friendly computer vision project that detects a chosen color in real time using a webcam and draws a bounding box around the detected object.

## Features

* Detects a specific color using the HSV color space
* Creates a binary mask for color segmentation
* Finds the detected object's bounding box
* Draws a rectangle around the detected object in real time
* Built using Python, OpenCV, NumPy, and Pillow

## Technologies Used

* Python
* OpenCV
* NumPy
* Pillow

## What I Learned

This project helped me understand several fundamental computer vision concepts:

* How a webcam captures video as a sequence of frames
* Why HSV color space is preferred over BGR/RGB for color detection
* How color thresholds are used to isolate specific colors
* How binary masks work (white = detected pixels, black = everything else)
* How bounding boxes are generated from detected regions
* How OpenCV processes each frame in real time

## Demo

![Demo Image](<demo.png>)

## Future Improvements

* Detect multiple colors simultaneously
* Detect complex objects with variations of multiple colors
* Support multiple detected objects
* Improve detection under varying lighting conditions

This project is part of my journey into Computer Vision and Machine Learning.