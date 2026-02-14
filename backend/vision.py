import torch
import torch.nn as nn
import torchvision.transforms as T
import torchvision.models as models

# Use ResNet50 for stronger feature extraction
# Remove the final classification layer to get rich 2048-dim embeddings
_base_model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
model = nn.Sequential(*list(_base_model.children())[:-1])  # Remove FC layer
model.eval()

# Standard ImageNet normalization for accurate feature extraction
transform = T.Compose([
    T.Resize((256, 256)),
    T.CenterCrop(224),
    T.ToTensor(),
    T.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def extract_features(image):
    """
    Extract a 2048-dimensional feature vector from a clothing image
    using ResNet50's penultimate layer (avgpool).
    
    These embeddings capture visual attributes like color, texture,
    shape, and pattern — ideal for similarity search.
    """
    # Convert to RGB if necessary (handles RGBA, grayscale, etc.)
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    img = transform(image).unsqueeze(0)
    
    with torch.no_grad():
        features = model(img)
    
    # Flatten from [1, 2048, 1, 1] to [2048]
    return features.squeeze().numpy()
