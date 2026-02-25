import os
import numpy as np
from PIL import Image
import torch
from transformers import AutoImageProcessor
from typing import List, Dict, Any

def calculate_similarity(img1, img2, processor):
    """Calculate similarity between two images using feature extraction"""
    # Process both images
    inputs1 = processor(images=img1, return_tensors="pt")
    inputs2 = processor(images=img2, return_tensors="pt")
    
    # Get pixel values and flatten
    features1 = inputs1['pixel_values'].flatten().numpy()
    features2 = inputs2['pixel_values'].flatten().numpy()
    
    # Calculate cosine similarity
    dot_product = np.dot(features1, features2)
    norm1 = np.linalg.norm(features1)
    norm2 = np.linalg.norm(features2)
    similarity = dot_product / (norm1 * norm2)
    
    return similarity

def find_similar_images(uploaded_image, predicted_label, processor, top_k: int = 3) -> List[Dict[str, Any]]:
    """Find similar images from the dataset"""
    similar_images: List[Dict[str, Any]] = []
    
    # Standardize paths for deployment
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    dataset_paths = [
        os.path.join(BASE_DIR, "dataset", "test"),
        os.path.join(BASE_DIR, "dataset", "train"),
        os.path.join(BASE_DIR, "dataset", "valid")
    ]
    
    for dataset_path in dataset_paths:
        if not os.path.exists(dataset_path):
            continue
            
        # If it's a directory with subdirectories (train/valid structure)
        if os.path.isdir(dataset_path):
            # Check if it has subdirectories for each disease class
            try:
                subdirs = [d for d in os.listdir(dataset_path) if os.path.isdir(os.path.join(dataset_path, d))]
                
                if subdirs:
                    # Search in disease-specific folders matching the predicted label
                    for subdir in subdirs:
                        # Only check folders that might match the predicted disease
                        subdir_path = os.path.join(dataset_path, subdir)
                        image_files = [f for f in os.listdir(subdir_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
                        
                        # Sample up to 20 images from each relevant folder
                        import random
                        sampled_files = random.sample(image_files, min(20, len(image_files)))
                        
                        for filename in sampled_files:
                            img_path = os.path.join(subdir_path, filename)
                            try:
                                dataset_img = Image.open(img_path).convert('RGB')
                                similarity = calculate_similarity(uploaded_image, dataset_img, processor)
                                similar_images.append({
                                    'path': img_path,
                                    'filename': f"{subdir}/{filename}",
                                    'similarity': float(similarity),
                                    'class': subdir
                                })
                            except Exception as e:
                                continue
                else:
                    # Flat directory structure
                    for filename in os.listdir(dataset_path):
                        if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                            img_path = os.path.join(dataset_path, filename)
                            try:
                                dataset_img = Image.open(img_path).convert('RGB')
                                similarity = calculate_similarity(uploaded_image, dataset_img, processor)
                                similar_images.append({
                                    'path': img_path,
                                    'filename': filename,
                                    'similarity': float(similarity),
                                    'class': 'unknown'
                                })
                            except Exception as e:
                                continue
            except Exception as e:
                print(f"Error processing {dataset_path}: {e}")
                continue
    
    # Sort by similarity and return top_k
    try:
        similar_images.sort(key=lambda x: float(x.get('similarity', 0.0)), reverse=True)
    except Exception:
        pass
    
    # Return a slice, ensuring it's treated as a list of dicts
    result: List[Dict[str, Any]] = similar_images[:top_k]
    return result
