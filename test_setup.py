import cv2
import mediapipe as mp
import numpy as np
import tensorflow as tf

print("OpenCV:", cv2.__version__)
print("MediaPipe:", mp.__version__)
print("TensorFlow:", tf.__version__)
print("NumPy:", np.__version__)

cap = cv2.VideoCapture(0)
if cap.isOpened():
    print("Webcam: OK")
    cap.release()
else:
    print("Webcam: NOT FOUND")