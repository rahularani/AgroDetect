# 🌱 AgroDetect AI

AI-powered plant disease detection system with **99.57% accuracy** using MobileNetV2.

## Features

✅ Detects 38 plant disease classes with 99.57% accuracy  
✅ Trained on 87,000+ real plant images  
✅ Shows top 3 predictions with confidence scores  
✅ Provides treatment recommendations for each disease  
✅ Compares uploaded images with reference dataset  
✅ Supports multiple crops: Apple, Tomato, Potato, Corn, Grape, Cherry, Pepper, and more

## Quick Start

### Installation

```bash
cd AgroDetectAI
pip install -r requirements.txt
```

### Run the App

```bash
streamlit run app.py
```

Access at: **http://localhost:8501**

## Supported Diseases (38 Classes)

### Crops Covered:
- 🍎 **Apple** (4): Scab, Black Rot, Cedar Rust, Healthy
- 🍅 **Tomato** (10): Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy
- 🥔 **Potato** (3): Early Blight, Late Blight, Healthy
- 🌽 **Corn** (4): Cercospora Leaf Spot, Common Rust, Northern Leaf Blight, Healthy
- 🍇 **Grape** (4): Black Rot, Esca, Leaf Spot, Healthy
- 🍒 **Cherry** (2): Powdery Mildew, Healthy
- 🫑 **Bell Pepper** (2): Bacterial Spot, Healthy
- 🍑 **Peach** (2): Bacterial Spot, Healthy
- Plus: Blueberry, Orange, Raspberry, Soybean, Squash, Strawberry

## Model Performance

- **Validation Accuracy**: 99.57%
- **Training Images**: 70,295
- **Validation Images**: 17,572
- **Architecture**: MobileNetV2 (lightweight, mobile-friendly)
- **Input Size**: 224x224 RGB images
- **Model Size**: ~14 MB

## Project Structure

```
AgroDetectAI/
├── app.py                      # Main Streamlit application
├── disease_info.py             # Treatment recommendations
├── requirements.txt            # Python dependencies
├── train_simple.py             # Model training script (if retraining needed)
│
├── model/                      # Trained model files
│   ├── trained_model.pth       # Model weights (99.57% accuracy)
│   └── trained_config.json     # Class labels and config
│
├── dataset/                    # Plant disease dataset
│   ├── train/                  # 70K training images (38 classes)
│   ├── valid/                  # 17K validation images
│   └── test/                   # Test images
│
└── utils/                      # Utility modules
    ├── predictor.py            # Disease prediction logic
    └── image_comparison.py     # Image similarity comparison
```

## How It Works

1. **Upload** a plant leaf image (JPG, PNG, JPEG)
2. **Detect** - AI analyzes the image using MobileNetV2
3. **Results** - See top 3 predictions with confidence scores
4. **Treatment** - Get recommended solutions for the detected disease
5. **Compare** - View similar images from the reference dataset

## Retraining (Optional)

If you want to retrain the model with different parameters:

```bash
python train_simple.py
```

This will:
- Train for 5 epochs (~3-4 hours on CPU)
- Save the best model automatically
- Achieve 95-99% accuracy

## Requirements

- Python 3.8+
- PyTorch
- torchvision
- Streamlit
- Pillow
- NumPy

## Dataset

- **Source**: Plant Village Dataset (Kaggle)
- **Size**: ~1.3 GB (images only)
- **Images**: 87,867 total
- **Classes**: 38 disease categories
- **License**: Copyright-authors

## Deployment

### Local
```bash
streamlit run app.py
```

### Streamlit Cloud
1. Push to GitHub
2. Go to https://share.streamlit.io
3. Connect your repository
4. Deploy with `app.py` as main file

## Performance Tips

- Use GPU for faster predictions (optional)
- Batch processing for multiple images
- Model is optimized for mobile deployment
- Lightweight architecture (14 MB)

## License

- Code: MIT License
- Dataset: Plant Village (copyright-authors)
- Model: Apache 2.0 (MobileNetV2)

## Acknowledgments

- Dataset: [Plant Village Dataset on Kaggle](https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset)
- Base Model: Google's MobileNetV2
- Framework: PyTorch + Streamlit

## Support

For issues or questions, please open an issue on GitHub.

---

**Built with ❤️ for farmers and agricultural professionals**
