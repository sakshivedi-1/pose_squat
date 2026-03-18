import sys
import os
# Ensure we can import other modules in the app directory reliably
app_dir = os.path.dirname(os.path.abspath(__file__))
if app_dir not in sys.path:
    sys.path.insert(0, app_dir)

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import cv2
import numpy as np
import mediapipe as mp

from pose_engine import ImagePoseEngine

app = FastAPI(
    title="2D to 3D Pose API",
    description="Extracts 3D pose landmarks from 2D images using MediaPipe."
)

pose_engine = None

@app.on_event("startup")
def startup_event():
    global pose_engine
    # Assuming code will be run from project root, models folder is adjacent to app folder
    # We will build an absolute path to be perfectly safe
    project_root = os.path.dirname(app_dir)
    model_path = os.path.join(project_root, "models", "pose_landmarker_full.task")
    pose_engine = ImagePoseEngine(model_path)


@app.post("/predict_3d")
async def predict_3d(file: UploadFile = File(...)):
    """
    Receives an uploaded image, runs the pose estimator, and returns
    the resulting 3D landmarks (x, y, z coordinates).
    """
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image.")

    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    img_cv2 = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if img_cv2 is None:
        raise HTTPException(status_code=400, detail="Could not read or decode the image.")

    rgb = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    result = pose_engine.detect(mp_image)

    # world landmarks are metric 3D (x, y, z all in meters with hip-center as origin)
    # this provides a true "3D structure" conversion of the pose.
    if result.pose_world_landmarks:
        landmarks = result.pose_world_landmarks[0]
    elif result.pose_landmarks:
        landmarks = result.pose_landmarks[0]
    else:
        return JSONResponse({"landmarks": []})

    landmarks_3d = []
    for lm in landmarks:
        landmarks_3d.append({
            "x": lm.x,
            "y": lm.y,
            "z": lm.z,
            "visibility": getattr(lm, "visibility", 1.0)
        })

    return JSONResponse({"landmarks": landmarks_3d})
