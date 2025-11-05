import torch
import torch.nn as nn
from torchvision import models
import json
import os
from typing import Tuple, Optional

# --- Configuration ---
MODEL_PATH = 'plant_disease_model.pth'  # Place trained model here
CLASSES_PATH = 'plant_disease_classes.json'  # Place classes.json here
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# --- Load Model Architecture ---
# We must load the same architecture as we used for training
def load_model() -> Tuple[Optional[nn.Module], list]:
    """
    Load the trained model and class names.
    For cloud deployment, this could be modified to load from cloud storage.
    """
    # Check if model and classes files exist
    if not os.path.exists(MODEL_PATH):
        print(f"Model file not found at {MODEL_PATH}.")
        print("For cloud deployment, this could connect to a cloud storage service to download the model.")
        return None, []
    
    if not os.path.exists(CLASSES_PATH):
        print(f"Classes file not found at {CLASSES_PATH}.")
        print("For cloud deployment, this could connect to a cloud storage service to download class names.")
        return None, []

    try:
        # Load class names
        with open(CLASSES_PATH) as f:
            class_names = json.load(f)
        num_classes = len(class_names)

        # Load model structure
        model = models.resnet18()  # Using resnet18 as in training
        num_ftrs = model.fc.in_features
        model.fc = nn.Linear(num_ftrs, num_classes)
        
        # Load trained weights
        model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
        model.to(DEVICE)
        model.eval()  # Set model to evaluation mode
        
        print("Model and class names loaded successfully.")
        print("For production deployment, consider:")
        print("1. Loading models from cloud storage (AWS S3, Google Cloud Storage)")
        print("2. Using model serving platforms (AWS SageMaker, Google AI Platform)")
        print("3. Implementing caching for faster inference")
        return model, class_names
    
    except Exception as e:
        print(f"Error loading model: {e}")
        print("Make sure the model was trained with the same architecture.")
        return None, []

# --- Prediction Function ---
model = None
class_names = []
softmax = None

try:
    model, class_names = load_model()
    if model is not None:
        softmax = nn.Softmax(dim=1)
except Exception as e:
    print(f"Failed to load model: {e}")

def get_prediction(image_tensor: torch.Tensor) -> Tuple[str, float]:
    """
    Runs inference on the preprocessed image tensor.
    
    For cloud deployment, this function could be enhanced to:
    1. Connect to remote model serving endpoints
    2. Implement load balancing across multiple model instances
    3. Add authentication and rate limiting
    4. Include monitoring and logging
    """
    global model, class_names, softmax
    
    if model is None or len(class_names) == 0 or softmax is None:
        try:
            m, c = load_model()
            if m is not None:
                model, class_names = m, c
                softmax = nn.Softmax(dim=1)
        except Exception as e:
            raise RuntimeError(f"Model not loaded properly. Cannot make predictions: {e}")
    
    if model is None or softmax is None:
        raise RuntimeError("Model could not be loaded. Cannot make predictions.")
        
    with torch.no_grad():
        inputs = image_tensor.to(DEVICE)
        outputs = model(inputs)
        
        # Get probabilities
        probs = softmax(outputs)
        confidence, pred_idx = torch.max(probs, 1)
        
        # Convert tensor to Python int for indexing
        pred_idx_int = int(pred_idx.item())
        class_name = class_names[pred_idx_int]
        confidence_score = float(confidence.item())
        
        return class_name, confidence_score