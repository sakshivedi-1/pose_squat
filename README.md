## How to Run the Program

1. Open the project folder in the terminal.

2. Create a virtual environment.

```
python -m venv venv
```

3. Activate the virtual environment.

Windows:

```
venv\Scripts\activate
```

Linux / Mac:

```
source venv/bin/activate
```

4. Install the required libraries.

```
pip install -r requirements.txt
```

5. Run the program
```
python app/main.py
```

---

## 2D-to-3D Pose API (New Feature)

We have introduced a standalone image-processing API that extracts 3D Depth parameters (`x`, `y`, `z`) utilizing the MediaPipe engine from a single 2D image.

### How to Run the API Service

1. Make sure your virtual environment is activated and requirements are installed as shown above.

2. Start the API Server:
```bash
python -m uvicorn app.api:app --host 0.0.0.0 --port 8000
```

3. Test the API:
You can visit the interactive Swagger Dashboard at `http://localhost:8000/docs` to manually upload images and inspect the 3D response.

Alternatively, you can run the provided test script in a separate terminal (with the virtual environment activated):
```bash
python test_api.py
```
