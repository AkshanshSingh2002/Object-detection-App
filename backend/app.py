from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import shutil
import os
import glob
from typing import List
from ultralytics import YOLO

app = FastAPI()

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       #http://localhost:5173
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load YOLO model
MODEL_PATH = "D://PracticeProgram//object_detection_project//backend//runs//detect//train//weights//best.pt"  # Make sure the model is placed here
model = YOLO(MODEL_PATH)

# Define paths
UPLOAD_DIR = "D://PracticeProgram//object_detection_project//backend//uploads"
OUTPUT_DIR = "D://PracticeProgram//object_detection_project//backend//output"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Serve output images as static files
app.mount("/static", StaticFiles(directory=OUTPUT_DIR), name="static")

@app.post("/predict")
async def predict(files: List[UploadFile] = File(...)):
    result_urls = []

    for file in files:
        try:

            # Extract the filename without the extension
            filename_without_ext = file.filename.rsplit(".", 1)[0]  # Takes everything before the last dot
            # Append `.jpg` as YOLO saves output images in this format
            safe_filename = f"{filename_without_ext}.jpg"
            # ✅ Replace spaces in the filename
            safe_filename = safe_filename.replace(" ", "_")  # Replace spaces with underscores
            
            # Save uploaded file
            saved_path = os.path.join(UPLOAD_DIR, safe_filename)
            try:
                with open(saved_path, "wb") as buffer:
                    shutil.copyfileobj(file.file, buffer)
            except Exception as e:
                print(f"Error saving file: {e}")

            
            # Perform Object detection on an image
            result = model(
                saved_path, 
                save=True, 
                project=OUTPUT_DIR,           #r"D:\PracticeProgram\object_detection_project\backend\runs\detect", 
                name="predict"
            )

            # ✅ Get the latest prediction folder dynamically
            predict_folders = sorted(
                glob.glob(os.path.join(OUTPUT_DIR, "predict*")), 
                key=os.path.getmtime
            )
            if not predict_folders:
                return JSONResponse(content={"error": "No prediction folder found"}, status_code=500)
            
            latest_prediction_folder = predict_folders[-1]
            
            print(safe_filename)
            # ✅ Generate the correct URL for React frontend
            result_urls.append(f"/static/{os.path.basename(latest_prediction_folder)}/{safe_filename}")
            
        except Exception as e:
            return JSONResponse(content={"error": str(e)}, status_code=500)

    return JSONResponse(content={"message": "Predictions complete!", "image_urls": result_urls})