from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pathlib import Path
import json
import os
import shutil
from datetime import datetime
from typing import List
import uuid

from predict import run_inference

app = FastAPI(title="AI Vision Hub API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define paths
BASE_DIR = Path(__file__).parent.parent
UPLOADS_DIR = BASE_DIR / "uploads"
SORTED_DIR = BASE_DIR / "sorted"
DATA_DIR = BASE_DIR / "data"
LOGS_FILE = DATA_DIR / "logs.json"

# Create directories if they don't exist
UPLOADS_DIR.mkdir(exist_ok=True)
SORTED_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

def load_logs() -> List[dict]:
    """Load logs from JSON file"""
    if not LOGS_FILE.exists():
        return []
    
    try:
        with open(LOGS_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_logs(logs: List[dict]):
    """Save logs to JSON file"""
    with open(LOGS_FILE, 'w') as f:
        json.dump(logs, f, indent=2)

def save_image_to_uploads(file: UploadFile, filename: str) -> Path:
    """Save uploaded image to uploads directory"""
    file_path = UPLOADS_DIR / filename
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    return file_path

def sort_image_by_label(source_path: Path, top_label: str):
    """Sort image into labeled directory"""
    if not top_label:
        return
    
    # Create label directory if it doesn't exist
    label_dir = SORTED_DIR / top_label
    label_dir.mkdir(exist_ok=True)
    
    # Copy image to sorted directory
    destination = label_dir / source_path.name
    shutil.copy2(source_path, destination)

def log_detection(filename: str, detections: List[dict]):
    """Log detection results to JSON file"""
    logs = load_logs()
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Log each detection
    for detection in detections:
        log_entry = {
            "filename": filename,
            "label": detection["label"],
            "confidence": detection["confidence"],
            "timestamp": timestamp
        }
        logs.append(log_entry)
    
    # If no detections, still log the attempt
    if not detections:
        log_entry = {
            "filename": filename,
            "label": "no_detection",
            "confidence": 0.0,
            "timestamp": timestamp
        }
        logs.append(log_entry)
    
    save_logs(logs)

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "AI Vision Hub API", "version": "1.0.0"}

@app.post("/predict")
async def predict_image(file: UploadFile = File(...)):
    """
    Upload an image and get AI predictions
    """
    try:
        # Validate file type
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Generate unique filename
        file_extension = Path(file.filename).suffix
        unique_filename = f"{uuid.uuid4().hex}{file_extension}"
        
        # Save uploaded file
        file_path = save_image_to_uploads(file, unique_filename)
        
        # Run inference
        result = run_inference(str(file_path))
        
        # Get top label for sorting
        top_label = None
        if result["detections"]:
            # Sort by confidence and get top detection
            sorted_detections = sorted(result["detections"], key=lambda x: x["confidence"], reverse=True)
            top_label = sorted_detections[0]["label"]
            
            # Sort image into appropriate folder
            sort_image_by_label(file_path, top_label)
        
        # Log the detection
        log_detection(result["filename"], result["detections"])
        
        # Return result with additional metadata
        response = {
            "success": True,
            "filename": result["filename"],
            "detections": result["detections"],
            "total_detections": len(result["detections"]),
            "top_label": top_label,
            "upload_path": str(file_path.relative_to(BASE_DIR)),
            "sorted_to": f"sorted/{top_label}" if top_label else None
        }
        
        return JSONResponse(content=response)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@app.get("/logs")
async def get_logs():
    """
    Get all detection logs for dashboard analytics
    """
    try:
        logs = load_logs()
        
        # Calculate some basic statistics
        total_detections = len([log for log in logs if log["label"] != "no_detection"])
        total_images = len(set(log["filename"] for log in logs))
        
        # Get label frequency
        label_counts = {}
        confidence_data = []
        
        for log in logs:
            if log["label"] != "no_detection":
                label_counts[log["label"]] = label_counts.get(log["label"], 0) + 1
                confidence_data.append({
                    "label": log["label"],
                    "confidence": log["confidence"],
                    "timestamp": log["timestamp"]
                })
        
        # Sort labels by frequency
        most_frequent_labels = sorted(label_counts.items(), key=lambda x: x[1], reverse=True)
        
        response = {
            "success": True,
            "logs": logs,
            "statistics": {
                "total_detections": total_detections,
                "total_images": total_images,
                "unique_labels": len(label_counts),
                "most_frequent_labels": most_frequent_labels[:10],  # Top 10
                "average_confidence": sum(item["confidence"] for item in confidence_data) / len(confidence_data) if confidence_data else 0
            },
            "confidence_data": confidence_data
        }
        
        return JSONResponse(content=response)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load logs: {str(e)}")

@app.delete("/logs")
async def clear_logs():
    """Clear all logs (useful for testing)"""
    try:
        save_logs([])
        return {"success": True, "message": "Logs cleared successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to clear logs: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)