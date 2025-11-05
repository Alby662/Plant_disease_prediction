import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, models, transforms
import os
import json
import platform

# --- Configuration ---
DATA_DIR = 'data/new_plant_diseases_dataset'
TRAIN_DIR = os.path.join(DATA_DIR, 'train')
VALID_DIR = os.path.join(DATA_DIR, 'valid')
MODEL_SAVE_PATH = 'plant_disease_model.pth'
CLASSES_SAVE_PATH = 'plant_disease_classes.json'
BATCH_SIZE = 32
NUM_EPOCHS = 10
LEARNING_RATE = 0.001  # This will be the *maximum* learning rate for OneCycle
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

print(f"Using device: {DEVICE}")

def check_dataset_availability():
    """Check if dataset is available and provide instructions if not"""
    if os.path.exists(TRAIN_DIR) and os.path.exists(VALID_DIR):
        print("Dataset found locally.")
        return True
    
    print("Dataset not found locally.")
    print("\nTo use this system, please:")
    print("1. Download the 'New Plant Diseases Dataset' from Kaggle:")
    print("   https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset")
    print("2. Extract the dataset")
    print("3. Place the 'train' and 'valid' folders in the following directory structure:")
    print("   data/")
    print("   └── new_plant_diseases_dataset/")
    print("       ├── train/")
    print("       └── valid/")
    return False


def main():
    """Main function to run the training pipeline."""
    
    # 1. Check dataset
    if not check_dataset_availability():
        print("Cannot proceed without dataset. Exiting.")
        exit(1)

    # 2. Data Preprocessing
    data_transforms = {
        'train': transforms.Compose([
            transforms.RandomResizedCrop(224),
            transforms.RandomHorizontalFlip(),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ]),
        'valid': transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ]),
    }

    # 3. Load Datasets
    try:
        image_datasets = {
            'train': datasets.ImageFolder(TRAIN_DIR, data_transforms['train']),
            'valid': datasets.ImageFolder(VALID_DIR, data_transforms['valid'])
        }

        # Handle num_workers based on OS
        num_workers = 0 if platform.system() == 'Windows' else 4

        dataloaders = {
            'train': DataLoader(image_datasets['train'], batch_size=BATCH_SIZE, shuffle=True, num_workers=num_workers),
            'valid': DataLoader(image_datasets['valid'], batch_size=BATCH_SIZE, shuffle=False, num_workers=num_workers)
        }

        dataset_sizes = {x: len(image_datasets[x]) for x in ['train', 'valid']}
        class_names = image_datasets['train'].classes
        num_classes = len(class_names)

        print(f"Found {num_classes} classes.")
        print(f"Training dataset size: {dataset_sizes['train']}")
        print(f"Validation dataset size: {dataset_sizes['valid']}")

        # Save class names
        with open(CLASSES_SAVE_PATH, 'w') as f:
            json.dump(class_names, f)
        
    except FileNotFoundError as e:
        print(f"Error: Could not find dataset directories. {e}")
        return
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    # 4. Model Definition (Using ResNet18)
    model = models.resnet18(pretrained=True)
    num_ftrs = model.fc.in_features
    model.fc = nn.Linear(num_ftrs, num_classes)
    model = model.to(DEVICE)

    # 5. Training Setup
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)
    
    # --- NEW: Add OneCycleLR scheduler from the reference code ---
    scheduler = optim.lr_scheduler.OneCycleLR(
        optimizer, 
        max_lr=LEARNING_RATE, 
        epochs=NUM_EPOCHS, 
        steps_per_epoch=len(dataloaders['train'])
    )

    # 6. Training Loop
    print("--- Starting Training ---")
    for epoch in range(NUM_EPOCHS):
        print(f'Epoch {epoch+1}/{NUM_EPOCHS}')
        print('-' * 10)

        for phase in ['train', 'valid']:
            if phase == 'train':
                model.train()
            else:
                model.eval()

            running_loss = 0.0
            running_corrects = 0

            # Set context for gradients (training) or no gradients (validation)
            with torch.set_grad_enabled(phase == 'train'):
                for inputs, labels in dataloaders[phase]:
                    inputs = inputs.to(DEVICE)
                    labels = labels.to(DEVICE)

                    optimizer.zero_grad()

                    outputs = model(inputs)
                    loss = criterion(outputs, labels)
                    _, preds = torch.max(outputs, 1)

                    if phase == 'train':
                        loss.backward()
                        optimizer.step()
                        # --- NEW: Step the scheduler on each batch ---
                        scheduler.step()

                    running_loss += loss.item() * inputs.size(0)
                    running_corrects += torch.sum(preds == labels.data)

            epoch_loss = running_loss / dataset_sizes[phase]
            epoch_acc = running_corrects / dataset_sizes[phase]

            print(f'{phase} Loss: {epoch_loss:.4f} Acc: {epoch_acc:.4f}')

    print('\nTraining complete')

    # 7. Save Model
    torch.save(model.state_dict(), MODEL_SAVE_PATH)
    print(f'Model saved to {MODEL_SAVE_PATH}')

if __name__ == "__main__":
    main()