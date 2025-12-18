import os
import shutil
from fastapi import FastAPI, UploadFile, File
from ultralytics import YOLO
import uvicorn

app = FastAPI()

# Load the AI model (YOLOv8 Nano)
model = YOLO('yolov8n.pt') 

@app.get("/")
def home():
    return {
        "message": "Welcome to Livestockify AI API.",
        "endpoints": {
            "health": "/health",
            "analyze": "/analyze_video (POST)"
        }
    }

@app.get("/health")
def health():
    return {"status": "OK", "message": "Bird API is Ready"}

@app.post("/analyze_video")
async def analyze_video(file: UploadFile = File(...)):
    # 1. Create folders if they don't exist
    os.makedirs("inputs", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)
    
    # 2. Save the uploaded file
    input_path = os.path.join("inputs", file.filename)
    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # 3. Run AI Tracking
    # project="outputs" saves results into the outputs folder
    results = model.track(
        source=input_path,
        persist=True,
        save=True,
        project="outputs",
        name="detection_results",
        exist_ok=True,
        classes=[14] # Class 14 is 'bird'
    )
    
    # 4. Extract unique bird IDs
    unique_bird_ids = set()
    for r in results:
        if r.boxes.id is not None:
            ids = r.boxes.id.int().tolist()
            unique_bird_ids.update(ids)

    return {
        "status": "Success",
        "birds_detected_total": len(unique_bird_ids),
        "video_saved_at": "outputs/detection_results"
    }

if __name__ == "__main__":
    # Use 127.0.0.1 so it works perfectly in your browser
    uvicorn.run(app, host="127.0.0.1", port=8000)