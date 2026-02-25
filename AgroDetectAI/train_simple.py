"""Quick training script for MobileNetV2"""
import torch
import torch.nn as nn
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader
import json

if __name__ == '__main__':
    print("🚀 Starting model training...")

    # Paths
    train_dir = "dataset/New Plant Diseases Dataset(Augmented)/New Plant Diseases Dataset(Augmented)/train"
    valid_dir = "dataset/New Plant Diseases Dataset(Augmented)/New Plant Diseases Dataset(Augmented)/valid"

    # Simple transforms
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])

    # Load data
    print("📂 Loading datasets...")
    train_data = datasets.ImageFolder(train_dir, transform=transform)
    val_data = datasets.ImageFolder(valid_dir, transform=transform)

    # Use num_workers=0 for Windows
    train_loader = DataLoader(train_data, batch_size=64, shuffle=True, num_workers=0)
    val_loader = DataLoader(val_data, batch_size=64, shuffle=False, num_workers=0)

    print(f"✅ Train: {len(train_data)} images, Val: {len(val_data)} images")
    print(f"✅ Classes: {len(train_data.classes)}")

    # Model
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"💻 Device: {device}")

    model = models.mobilenet_v2(pretrained=True)
    model.classifier[1] = nn.Linear(model.last_channel, len(train_data.classes))
    model = model.to(device)

    # Training setup
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.0001)

    # Train for 5 epochs (quick training)
    epochs = 5
    best_acc = 0

    for epoch in range(epochs):
        print(f"\n📊 Epoch {epoch+1}/{epochs}")
        
        # Train
        model.train()
        train_correct = 0
        train_total = 0
        
        for i, (images, labels) in enumerate(train_loader):
            images, labels = images.to(device), labels.to(device)
            
            outputs = model(images)
            loss = criterion(outputs, labels)
            
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            
            _, predicted = outputs.max(1)
            train_total += labels.size(0)
            train_correct += predicted.eq(labels).sum().item()
            
            if (i+1) % 100 == 0:
                print(f"  Batch {i+1}/{len(train_loader)}, Acc: {100.*train_correct/train_total:.2f}%")
        
        train_acc = 100.*train_correct/train_total
        print(f"✅ Train Accuracy: {train_acc:.2f}%")
        
        # Validate
        model.eval()
        val_correct = 0
        val_total = 0
        
        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = model(images)
                _, predicted = outputs.max(1)
                val_total += labels.size(0)
                val_correct += predicted.eq(labels).sum().item()
        
        val_acc = 100.*val_correct/val_total
        print(f"✅ Validation Accuracy: {val_acc:.2f}%")
        
        if val_acc > best_acc:
            best_acc = val_acc
            # Save model
            torch.save(model.state_dict(), 'model/trained_model.pth')
            
            # Save class mapping
            id2label = {i: name for i, name in enumerate(train_data.classes)}
            with open('model/trained_config.json', 'w') as f:
                json.dump({'id2label': id2label, 'num_classes': len(train_data.classes)}, f, indent=2)
            
            print(f"💾 Saved model with {val_acc:.2f}% accuracy")

    print(f"\n🎉 Training complete! Best accuracy: {best_acc:.2f}%")
