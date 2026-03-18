## AI Pose Trainer & 2D-to-3D Pose API

This project contains two main components:
1. A live Video/Webcam Pose Trainer stream (`app/main.py`)
2. A single-image 2D-to-3D Pose Extraction API (`app/api.py`)

### How to Setup the Environment

1. Open the project folder in the terminal.

2. Create a virtual environment.
```bash
python -m venv venv
```

3. Activate the virtual environment.

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / Mac:**
```bash
source venv/bin/activate
```

4. Install the required libraries.
```bash
pip install -r requirements.txt
```

---

### Option 1: Run the Live Pose Trainer
The original application overlays pose tracking on a video or webcam feed.
```bash
python app/main.py
```

---

### Option 2: Run the 2D-to-3D FastAPI Service
We have introduced a standalone image-processing API that extracts 3D Depth parameters (`x`, `y`, `z`) utilizing the MediaPipe engine.

1. Start the API Server:
```bash
python -m uvicorn app.api:app --host 0.0.0.0 --port 8000
```

2. Test the API:
You can visit the interactive Swagger Dashboard at `http://localhost:8000/docs` to manually upload images and inspect the 3D response.

Alternatively, you can run the provided test script in a separate terminal:
```bash
python test_api.py
```
