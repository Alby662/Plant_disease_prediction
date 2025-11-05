# Cloud Deployment Guide for Plant Disease Prediction System

This guide explains how to modify the plant disease prediction system to work with remote/cloud-based dataset access, eliminating the need for local dataset storage.

## Overview

The current implementation requires local storage of the "New Plant Diseases Dataset" for model training. This guide provides instructions for modifying the system to access datasets remotely through cloud services.

## Cloud-Based Dataset Access Solutions

### 1. AWS S3 Integration

#### Setup Instructions:
1. Create an AWS account
2. Set up an S3 bucket for dataset storage
3. Upload the plant disease dataset to the bucket
4. Configure IAM roles for secure access

#### Code Modifications:
```python
# In train.py, replace local file access with S3 access
import boto3
from botocore.exceptions import NoCredentialsError

def download_dataset_from_s3():
    s3 = boto3.client('s3')
    try:
        s3.download_file('your-bucket-name', 'new-plant-diseases-dataset.zip', 'data/dataset.zip')
        # Extract the dataset
        import zipfile
        with zipfile.ZipFile('data/dataset.zip', 'r') as zip_ref:
            zip_ref.extractall('data/')
        return True
    except NoCredentialsError:
        print("AWS credentials not found")
        return False
```

### 2. Google Cloud Storage Integration

#### Setup Instructions:
1. Create a Google Cloud account
2. Set up a Cloud Storage bucket
3. Upload the dataset to the bucket
4. Configure service account credentials

#### Code Modifications:
```python
# In train.py, add GCS access
from google.cloud import storage

def download_dataset_from_gcs():
    client = storage.Client()
    bucket = client.bucket('your-bucket-name')
    blob = bucket.blob('new-plant-diseases-dataset.zip')
    blob.download_to_filename('data/dataset.zip')
    # Extract the dataset
    import zipfile
    with zipfile.ZipFile('data/dataset.zip', 'r') as zip_ref:
        zip_ref.extractall('data/')
    return True
```

### 3. Azure Blob Storage Integration

#### Setup Instructions:
1. Create an Azure account
2. Set up a Blob Storage container
3. Upload the dataset to the container
4. Configure access keys

#### Code Modifications:
```python
# In train.py, add Azure Blob Storage access
from azure.storage.blob import BlobServiceClient

def download_dataset_from_azure():
    connect_str = os.getenv('AZURE_STORAGE_CONNECTION_STRING')
    blob_service_client = BlobServiceClient.from_connection_string(connect_str)
    blob_client = blob_service_client.get_blob_client(
        container='datasets', 
        blob='new-plant-diseases-dataset.zip'
    )
    with open('data/dataset.zip', 'wb') as download_file:
        download_file.write(blob_client.download_blob().readall())
    # Extract the dataset
    import zipfile
    with zipfile.ZipFile('data/dataset.zip', 'r') as zip_ref:
        zip_ref.extractall('data/')
    return True
```

## Remote Dataset Streaming

For production environments, consider streaming datasets directly without downloading:

### PyTorch Dataset with Remote Access

```python
# Create a custom dataset class for remote access
from torch.utils.data import Dataset
from PIL import Image
import requests
from io import BytesIO

class RemotePlantDiseaseDataset(Dataset):
    def __init__(self, dataset_manifest_url, transform=None):
        """
        Initialize dataset with remote manifest file
        """
        self.transform = transform
        # Download manifest containing image URLs and labels
        response = requests.get(dataset_manifest_url)
        self.data = response.json()  # Assumes JSON format
        
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        item = self.data[idx]
        # Download image directly from URL
        response = requests.get(item['image_url'])
        image = Image.open(BytesIO(response.content)).convert('RGB')
        
        label = item['label']
        
        if self.transform:
            image = self.transform(image)
            
        return image, label
```

## Model Serving in the Cloud

### 1. AWS SageMaker Deployment

```python
# For model deployment on SageMaker
import sagemaker
from sagemaker.pytorch import PyTorchModel

# Deploy model
sagemaker_model = PyTorchModel(
    model_data='s3://your-bucket/model.pth',
    role='your-sagemaker-role',
    entry_point='inference.py',
    framework_version='1.8.0',
    py_version='py3'
)

predictor = sagemaker_model.deploy(
    initial_instance_count=1,
    instance_type='ml.m5.large'
)
```

### 2. Google AI Platform Deployment

```python
# For model deployment on Google AI Platform
from google.cloud import aiplatform

aiplatform.init(project='your-project-id', location='us-central1')

model = aiplatform.Model.upload(
    display_name='plant-disease-model',
    model_path='gs://your-bucket/model.pth',
    serving_container_image_uri='gcr.io/cloud-aiplatform/prediction/pytorch-gpu.1-8:latest'
)

endpoint = model.deploy(
    machine_type='n1-standard-4',
    accelerator_type='NVIDIA_TESLA_T4',
    accelerator_count=1
)
```

### 3. Azure ML Deployment

```python
# For model deployment on Azure ML
from azureml.core import Workspace, Model
from azureml.core.webservice import AciWebservice
from azureml.core.model import InferenceConfig

# Register model
model = Model.register(
    workspace=ws,
    model_path='plant_disease_model.pth',
    model_name='plant-disease-model'
)

# Deploy model
inference_config = InferenceConfig(entry_script='score.py', environment=myenv)
aci_config = AciWebservice.deploy_configuration(cpu_cores=1, memory_gb=1)

service = Model.deploy(
    workspace=ws,
    name='plant-disease-service',
    models=[model],
    inference_config=inference_config,
    deployment_config=aci_config
)
service.wait_for_deployment(show_output=True)
```

## Environment Configuration

### Environment Variables Setup

Create a `.env` file for cloud configuration:

```env
# AWS Configuration
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_DEFAULT_REGION=us-west-2

# Google Cloud Configuration
GOOGLE_APPLICATION_CREDENTIALS=path/to/service-account-key.json

# Azure Configuration
AZURE_STORAGE_CONNECTION_STRING=your_connection_string

# Dataset Configuration
DATASET_SOURCE=s3  # or gcs, azure, kaggle
DATASET_BUCKET=plant-disease-dataset
DATASET_PATH=train
```

### Docker Configuration for Cloud Deployment

Create a `Dockerfile` for containerized deployment:

```dockerfile
FROM python:3.8-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Install cloud-specific dependencies
RUN pip install boto3 google-cloud-storage azure-storage-blob

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Kubernetes Deployment

For scalable deployment, use Kubernetes with Helm charts:

```yaml
# deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: plant-disease-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: plant-disease-api
  template:
    metadata:
      labels:
        app: plant-disease-api
    spec:
      containers:
      - name: api
        image: your-registry/plant-disease-api:latest
        ports:
        - containerPort: 8000
        envFrom:
        - secretRef:
            name: cloud-credentials
        volumeMounts:
        - name: model-storage
          mountPath: /app/models
      volumes:
      - name: model-storage
        persistentVolumeClaim:
          claimName: model-pvc
```

## CI/CD Pipeline for Cloud Deployment

### GitHub Actions Workflow

```yaml
# .github/workflows/deploy.yml
name: Deploy to Cloud

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.8
    
    - name: Install dependencies
      run: |
        pip install -r backend/requirements.txt
        pip install boto3 google-cloud-storage azure-storage-blob
    
    - name: Run tests
      run: python -m pytest
    
    - name: Deploy to AWS
      env:
        AWS_ACCESS_KEY_ID: ${{ secrets.AWS_ACCESS_KEY_ID }}
        AWS_SECRET_ACCESS_KEY: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
      run: |
        # Deploy code to AWS
        aws s3 sync . s3://your-bucket/plant-disease-app/
        
    - name: Update container
      run: |
        # Build and push Docker image
        docker build -t your-registry/plant-disease-api:latest .
        docker push your-registry/plant-disease-api:latest
```

## Monitoring and Logging

### Cloud Monitoring Setup

```python
# Add monitoring to backend/main.py
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.post("/predict")
async def predict_image(file: UploadFile = File(...)):
    start_time = datetime.now()
    logger.info(f"Prediction request received at {start_time}")
    
    try:
        # ... existing prediction code ...
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        logger.info(f"Prediction completed in {duration} seconds")
        
        return result
    except Exception as e:
        logger.error(f"Prediction failed: {str(e)}")
        raise
```

## Security Considerations

### 1. Authentication and Authorization

```python
# Add JWT authentication
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt

security = HTTPBearer()

@app.post("/predict")
async def predict_image(
    file: UploadFile = File(...),
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    try:
        # Verify JWT token
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        # Proceed with prediction
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
```

### 2. Rate Limiting

```python
# Add rate limiting
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/predict")
@limiter.limit("10/minute")
async def predict_image(request: Request, file: UploadFile = File(...)):
```

## Cost Optimization

### 1. Caching Frequently Accessed Data

```python
# Add Redis caching
import redis
import json

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def get_cached_prediction(image_hash):
    cached = redis_client.get(f"prediction:{image_hash}")
    if cached:
        return json.loads(cached)
    return None

def cache_prediction(image_hash, result):
    redis_client.setex(
        f"prediction:{image_hash}",
        3600,  # Cache for 1 hour
        json.dumps(result)
    )
```

### 2. Auto-scaling Configuration

```yaml
# Kubernetes Horizontal Pod Autoscaler
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: plant-disease-api-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: plant-disease-api
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

## Implementation Roadmap

### Phase 1: Basic Cloud Integration (2-3 days)
- Set up cloud storage account
- Modify training script for remote dataset access
- Test dataset downloading and extraction

### Phase 2: Model Serving (3-4 days)
- Containerize the application
- Deploy to cloud platform
- Set up load balancing

### Phase 3: Advanced Features (5-7 days)
- Implement authentication
- Add monitoring and logging
- Set up CI/CD pipeline

### Phase 4: Optimization (Ongoing)
- Implement caching
- Set up auto-scaling
- Optimize costs

## Benefits of Cloud Deployment

1. **No Local Storage Requirements**: Eliminates need for large local datasets
2. **Scalability**: Automatically scale based on demand
3. **High Availability**: Cloud providers offer 99.9%+ uptime
4. **Global Access**: Deploy in multiple regions for better performance
5. **Cost Efficiency**: Pay only for resources used
6. **Security**: Enterprise-grade security features
7. **Maintenance**: Automatic updates and patching

## Conclusion

By implementing these cloud-based solutions, the plant disease prediction system can:
- Access datasets remotely without local storage
- Scale automatically based on demand
- Provide high availability and reliability
- Reduce maintenance overhead
- Enable global access to the service

The modifications outlined in this guide will transform the system from a locally-dependent application to a fully cloud-native solution.