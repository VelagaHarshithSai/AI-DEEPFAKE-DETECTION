import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image


# ==========================================
# SETTINGS
# ==========================================

MODEL_PATH = "models/deepfake_detector.pth"

IMAGE_SIZE = 128


# ==========================================
# DEVICE
# ==========================================

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


# ==========================================
# LOAD MODEL
# ==========================================

model = models.resnet18(weights=None)

number_of_features = model.fc.in_features

model.fc = nn.Linear(
    number_of_features,
    2
)

model.load_state_dict(
    torch.load(
        MODEL_PATH,
        map_location=device
    )
)

model = model.to(device)

model.eval()


# ==========================================
# IMAGE PREPROCESSING
# ==========================================

transform = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# ==========================================
# DETECT IMAGE
# ==========================================

def detect_image(image_path):

    image = Image.open(image_path).convert("RGB")

    image = transform(image)

    image = image.unsqueeze(0)

    image = image.to(device)


    with torch.no_grad():

        output = model(image)

        probabilities = torch.softmax(
            output,
            dim=1
        )

        confidence, predicted = torch.max(
            probabilities,
            1
        )


    predicted_class = predicted.item()

    confidence_value = confidence.item() * 100


    # Classes from CIFAKE:
    # 0 = FAKE
    # 1 = REAL

    if predicted_class == 0:

        label = "LIKELY AI-GENERATED"

    else:

        label = "LIKELY REAL"


    return {
        "label": label,
        "confidence": confidence_value
    }