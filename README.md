# 🌿 Plant Disease Prediction Project

This project is a full-stack web application that uses a deep learning model to identify plant leaf diseases from images. It features a React.js frontend for a smooth user experience and a Python (FastAPI) backend to serve the PyTorch model.

## 🚀 Features

  * **AI-Powered Diagnosis:** Utilizes a trained PyTorch model (ResNet18) to classify 38 different plant diseases.
  * **Modern UI:** A clean, professional, and responsive frontend built with React.js.
  * **Drag & Drop Upload:** Easy-to-use dropzone for users to upload leaf images.
  * **Instant Results:** Displays the predicted disease, a confidence score, and a practical remedy suggestion.
  * **Scalable Backend:** The model is served via a high-performance FastAPI backend.

-----

## 🛠 Tech Stack

  * **Frontend:** React.js, Axios, React-Dropzone
  * **Backend:** Python, FastAPI, Uvicorn
  * **Machine Learning:** PyTorch, Torchvision
  * **Core Libraries:** Pillow, python-multipart

-----

## 📁 Project Structure

```
Plant_Disease_Project/
│
├── ml_training/
│   └── train.py                # Script to train the model
│
├── backend/
│   ├── main.py                 # FastAPI app
│   ├── model_loader.py         # Loads the .pth model
│   ├── suggestions.py          # Contains remedy info
│   ├── utils.py                # Image preprocessing
│   ├── requirements.txt        # Backend dependencies
│   ├── plant_disease_model.pth # Trained model file
│   └── plant_disease_classes.json # Model class names
│
├── frontend/
│   ├── public/
│   │   └── index.html          # Add Font Awesome CDN here
│   ├── src/
│   │   ├── App.js              # Main React component
│   │   └── App.css             # Styles
│   └── package.json            # Frontend dependencies
│
├── CLOUD_DEPLOYMENT_GUIDE.md   # Cloud deployment instructions
├── PROJECT_AUDIT.md            # Comprehensive project audit
└── README.md                   # You are here!
```

-----

## 🏁 How to Run Locally

Follow these steps to get the project running on your local machine.

### Prerequisites

  * Python 3.8+
  * Node.js and npm (or yarn)
  * `pip` for Python packages

### 1\. Dataset Preparation

First, you need to obtain the "New Plant Diseases Dataset":

1.  Go to: https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset
2.  Download the dataset
3.  Extract it and organize the folder structure as follows:
    ```
    data/
    └── new_plant_diseases_dataset/
        ├── train/
        └── valid/
    ```
4.  Place this `data` folder in the `ml_training` directory

### 2\. ML Model Training (Optional)

If you want to retrain the model or use a custom dataset:

1.  Navigate to the `ml_training` folder.
2.  Install dependencies:
    ```bash
    pip install torch torchvision
    ```
3.  Run the training script:
    ```bash
    python train.py
    ```
4.  This will create `plant_disease_model.pth` and `plant_disease_classes.json`.
5.  **Important:** Copy both of these generated files into the `backend/` folder.

### 3\. Backend Setup (FastAPI)

1.  Open a terminal and navigate to the `backend` folder:
    ```bash
    cd backend
    ```
2.  Install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```
3.  Ensure you have the model files (`plant_disease_model.pth` and `plant_disease_classes.json`) in this directory
4.  Run the FastAPI server:
    ```bash
    uvicorn main:app --reload
    ```
5.  The backend will be running at `http://127.0.0.1:8000`. You can see the API docs at `http://127.0.0.1:8000/docs`.

### 4\. Frontend Setup (React)

1.  Open a **second terminal** and navigate to the `frontend` folder:
    ```bash
    cd frontend
    ```
2.  **Important:** Add the Font Awesome CDN link to `frontend/public/index.html` inside the `<head>` tag:
    ```html
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    ```
3.  Install the required npm packages:
    ```bash
    npm install
    ```
4.  Run the React development server:
    ```bash
    npm start
    ```
5.  Your browser will automatically open to `http://localhost:3000`, where you can use the application.

-----

## ☁️ Cloud Deployment

This project can be easily deployed to cloud platforms without requiring local dataset storage:

### Cloud Deployment Options

1. **AWS Deployment**
   - Use AWS S3 for dataset storage
   - Deploy model with AWS SageMaker
   - Serve API through AWS Lambda or EC2

2. **Google Cloud Deployment**
   - Store datasets in Google Cloud Storage
   - Deploy model with Google AI Platform
   - Serve API through Google Cloud Run

3. **Azure Deployment**
   - Use Azure Blob Storage for datasets
   - Deploy model with Azure ML
   - Serve API through Azure App Service

### Remote Dataset Access

For production use, the system can be configured to:
- Access datasets directly from cloud storage services
- Stream data without local downloads
- Use pre-trained models stored in cloud object storage
- Implement caching for frequently accessed data

See [CLOUD_DEPLOYMENT_GUIDE.md](CLOUD_DEPLOYMENT_GUIDE.md) for detailed instructions on cloud deployment configurations.

-----

## 📸 Screenshots

### Prediction Result

### Upload Interface

## API Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check endpoint
- `POST /predict` - Upload an image to get disease prediction
- `GET /dataset/info` - Information about the training dataset
- `GET /model/info` - Information about the ML model

## Troubleshooting

### Common Issues

1. **CUDA Out of Memory**: Reduce the batch size in `train.py`
2. **Model Loading Errors**: Ensure you've trained the model first and copied the model files to the backend
3. **CORS Issues**: Make sure both frontend and backend are running
4. **Port Conflicts**: Change the ports in `main.py` and frontend configuration
5. **Missing Font Awesome Icons**: Ensure you've added the CDN link to `index.html`

### Windows-Specific Notes

- Use forward slashes (/) in file paths for cross-platform compatibility
- When installing PyTorch on Windows, you might need to install it separately:
  ```bash
  pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
  ```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a pull request

## License

This project is licensed under the MIT License.