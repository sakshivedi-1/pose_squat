import cv2
import requests
import time
import os

print("Extracting test frame from video...")
cap = cv2.VideoCapture("reference/squat.mp4")
ret, frame = cap.read()
cap.release()

if ret:
    cv2.imwrite("test_frame.jpg", frame)
    print("Frame saved. Sending to API...")
    url = "http://localhost:8000/predict_3d"
    
    try:
        with open("test_frame.jpg", "rb") as f:
            response = requests.post(url, files={"file": f})
        
        print("Status Code:", response.status_code)
        
        data = response.json()
        landmarks = data.get("landmarks", [])
        if len(landmarks) > 0:
            print(f"Success! Detected {len(landmarks)} 3D precision landmarks.")
            print("First landmark sample:", landmarks[0])
        else:
            print("Response:", data)
    except Exception as e:
        print("Error connecting to API:", e)
else:
    print("Could not read frame from video to test")
