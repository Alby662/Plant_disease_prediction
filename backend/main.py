from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from utils import preprocess_image
from model_loader import get_prediction
import uvicorn
import traceback
from typing import Dict, Any
import os

app = FastAPI(title="Plant Disease Prediction API")

# --- CORS Middleware ---
# Allow requests from your React frontend
origins = [
    "http://localhost:3000",  # Default React dev server
    "http://localhost:8000",  # Backend server
    "http://127.0.0.1:3000",  # Alternative localhost
    "http://127.0.0.1:8000",  # Alternative backend
    "*"  # Allow all origins (for development only)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Plant Disease Prediction API"}

@app.post("/predict")
async def predict_image(file: UploadFile = File(...)) -> Dict[str, Any]:
    """
    Accepts an image file, processes it, and returns the prediction.
    """
    # Check if file is an image
    if file.content_type is None or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload an image.")

    try:
        # Read image
        image_bytes = await file.read()
        
        # Check if image is empty
        if len(image_bytes) == 0:
            raise HTTPException(status_code=400, detail="Empty image file provided.")
        
        # Preprocess
        image_tensor = preprocess_image(image_bytes)
        
        # Predict
        class_name, confidence = get_prediction(image_tensor)
        
        # For a production system with remote dataset access, we could:
        # 1. Connect to a cloud storage service (AWS S3, Google Cloud Storage)
        # 2. Use a database to store and retrieve additional information
        # 3. Implement caching for frequently requested predictions
        # 4. Add authentication and rate limiting
        
        return {
            "disease": class_name,
            "confidence": f"{confidence * 100:.2f}%"
        }
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log the full traceback for debugging
        print(f"Error during prediction: {e}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}

# Additional endpoints for remote dataset access
@app.get("/dataset/info")
def dataset_info():
    """
    Provides information about the dataset used for training.
    In a production system, this could connect to a remote dataset API.
    """
    return {
        "name": "New Plant Diseases Dataset (Augmented)",
        "classes": 38,
        "source": "Kaggle",
        "url": "https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset",
        "description": "A dataset for plant disease classification containing 38 classes of plant diseases.",
        "remote_access": "For production deployment, this system can be configured to access datasets remotely through cloud storage services."
    }

@app.get("/model/info")
def model_info():
    """
    Provides information about the model.
    """
    return {
        "architecture": "ResNet18",
        "framework": "PyTorch",
        "input_size": "224x224 RGB images",
        "classes": 38,
        "remote_access": "Model can be served through cloud platforms like AWS SageMaker, Google AI Platform, or Azure ML."
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)