import os
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, models, transforms
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix

# ==============================
# SETTINGS
# ==============================

TRAIN_DIR = "CIFAKE/train"
TEST_DIR = "CIFAKE/test"

IMAGE_SIZE = 128
BATCH_SIZE = 16
EPOCHS = 3
LEARNING_RATE = 0.0001

IMAGES_PER_CLASS = 1000
TEST_IMAGES_PER_CLASS = 200

MODEL_PATH = "models/deepfake_detector.pth"


# ==============================
# DEVICE
# ==============================

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("Using device:", device)


# ==============================
# TRANSFORMS
# ==============================

transform = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# ==============================
# LOAD DATASET
# ==============================

train_dataset = datasets.ImageFolder(
    TRAIN_DIR,
    transform=transform
)

test_dataset = datasets.ImageFolder(
    TEST_DIR,
    transform=transform
)

print("\nClasses:", train_dataset.classes)


# ==============================
# SELECT SMALL SUBSET
# ==============================

def create_subset(dataset, images_per_class):

    class_indices = {}

    for index, (_, label) in enumerate(dataset.samples):

        if label not in class_indices:
            class_indices[label] = []

        if len(class_indices[label]) < images_per_class:
            class_indices[label].append(index)

    selected_indices = []

    for label in class_indices:
        selected_indices.extend(class_indices[label])

    return Subset(dataset, selected_indices)


train_subset = create_subset(
    train_dataset,
    IMAGES_PER_CLASS
)

test_subset = create_subset(
    test_dataset,
    TEST_IMAGES_PER_CLASS
)

print("Training images:", len(train_subset))
print("Testing images:", len(test_subset))


# ==============================
# DATA LOADERS
# ==============================

train_loader = DataLoader(
    train_subset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

test_loader = DataLoader(
    test_subset,
    batch_size=BATCH_SIZE,
    shuffle=False
)


# ==============================
# LOAD RESNET18
# ==============================

print("\nLoading ResNet18...")

model = models.resnet18(
    weights=models.ResNet18_Weights.DEFAULT
)

number_of_features = model.fc.in_features

model.fc = nn.Linear(
    number_of_features,
    2
)

model = model.to(device)


# ==============================
# LOSS + OPTIMIZER
# ==============================

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=LEARNING_RATE
)


# ==============================
# TRAINING
# ==============================

print("\nStarting training...\n")

for epoch in range(EPOCHS):

    model.train()

    running_loss = 0.0

    for images, labels in train_loader:

        images = images.to(device)
        labels = labels.to(device)

        optimizer.zero_grad()

        outputs = model(images)

        loss = criterion(
            outputs,
            labels
        )

        loss.backward()

        optimizer.step()

        running_loss += loss.item()

    average_loss = (
        running_loss / len(train_loader)
    )

    print(
        f"Epoch [{epoch + 1}/{EPOCHS}] "
        f"Loss: {average_loss:.4f}"
    )


# ==============================
# EVALUATION
# ==============================

print("\n==============================")
print("TEST RESULTS")
print("==============================")

model.eval()

all_predictions = []
all_labels = []

with torch.no_grad():

    for images, labels in test_loader:

        images = images.to(device)

        outputs = model(images)

        predictions = torch.argmax(
            outputs,
            dim=1
        )

        all_predictions.extend(
            predictions.cpu().numpy()
        )

        all_labels.extend(
            labels.numpy()
        )


# ==============================
# METRICS
# ==============================

accuracy = accuracy_score(
    all_labels,
    all_predictions
)

precision = precision_score(
    all_labels,
    all_predictions,
    average="binary"
)

recall = recall_score(
    all_labels,
    all_predictions,
    average="binary"
)

matrix = confusion_matrix(
    all_labels,
    all_predictions
)


print(
    f"\nAccuracy: {accuracy * 100:.2f}%"
)

print(
    f"Precision: {precision * 100:.2f}%"
)

print(
    f"Recall: {recall * 100:.2f}%"
)

print("\nConfusion Matrix:")
print(matrix)


# ==============================
# SAVE MODEL
# ==============================

os.makedirs(
    "models",
    exist_ok=True
)

torch.save(
    model.state_dict(),
    MODEL_PATH
)

print("\nModel saved successfully!")
print("Location:", MODEL_PATH)