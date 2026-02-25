disease_solutions = {
    # Apple
    "Apple Scab": "Remove infected leaves. Apply fungicide containing captan or sulfur. Ensure good air circulation.",
    "Apple with Black Rot": "Prune infected branches. Apply fungicide. Remove mummified fruits and infected wood.",
    "Cedar Apple Rust": "Remove nearby cedar trees if possible. Apply fungicide in spring. Rake and destroy fallen leaves.",
    "Healthy Apple": "Your apple plant is healthy! Continue regular care and monitoring.",
    
    # Blueberry
    "Healthy Blueberry Plant": "Your blueberry plant is healthy! Maintain acidic soil and regular watering.",
    
    # Cherry
    "Cherry with Powdery Mildew": "Apply sulfur or potassium bicarbonate spray. Improve air circulation. Prune dense growth.",
    "Healthy Cherry Plant": "Your cherry plant is healthy! Continue proper pruning and care.",
    
    # Corn
    "Corn (Maize) with Cercospora and Gray Leaf Spot": "Use resistant varieties. Apply fungicide if severe. Practice crop rotation.",
    "Corn (Maize) with Common Rust": "Plant resistant varieties. Apply fungicide if needed. Remove infected leaves.",
    "Corn (Maize) with Northern Leaf Blight": "Use resistant hybrids. Apply fungicide. Practice crop rotation and remove crop debris.",
    "Healthy Corn (Maize) Plant": "Your corn is healthy! Maintain proper spacing and fertilization.",
    
    # Grape
    "Grape with Black Rot": "Remove infected fruit and leaves. Apply fungicide. Prune for better air circulation.",
    "Grape with Esca (Black Measles)": "Remove infected vines. No cure available. Maintain vine health through proper nutrition.",
    "Grape with Isariopsis Leaf Spot": "Apply copper-based fungicide. Remove infected leaves. Improve drainage.",
    "Healthy Grape Plant": "Your grape vine is healthy! Continue proper pruning and training.",
    
    # Orange
    "Orange with Citrus Greening": "No cure available. Remove infected trees. Control psyllid insects. Use disease-free nursery stock.",
    
    # Peach
    "Peach with Bacterial Spot": "Use copper sprays. Plant resistant varieties. Avoid overhead irrigation.",
    "Healthy Peach Plant": "Your peach tree is healthy! Continue regular pruning and care.",
    
    # Pepper
    "Bell Pepper with Bacterial Spot": "Use copper-based bactericide. Remove infected plants. Practice crop rotation.",
    "Healthy Bell Pepper Plant": "Your pepper plant is healthy! Maintain consistent watering.",
    
    # Potato
    "Potato with Early Blight": "Apply fungicide containing chlorothalonil. Remove infected leaves. Practice crop rotation.",
    "Potato with Late Blight": "Apply fungicide immediately. Remove infected plants. Avoid overhead watering.",
    "Healthy Potato Plant": "Your potato plant is healthy! Monitor regularly for any signs of disease.",
    
    # Raspberry
    "Healthy Raspberry Plant": "Your raspberry plant is healthy! Continue proper pruning and mulching.",
    
    # Soybean
    "Healthy Soybean Plant": "Your soybean plant is healthy! Maintain proper spacing and weed control.",
    
    # Squash
    "Squash with Powdery Mildew": "Apply neem oil or sulfur spray. Improve air circulation. Water at soil level.",
    
    # Strawberry
    "Strawberry with Leaf Scorch": "Remove infected leaves. Improve air circulation. Apply fungicide if severe.",
    "Healthy Strawberry Plant": "Your strawberry plant is healthy! Continue regular watering and mulching.",
    
    # Tomato
    "Tomato with Bacterial Spot": "Use copper sprays. Remove infected leaves. Avoid overhead watering.",
    "Tomato with Early Blight": "Apply fungicide. Remove lower leaves. Mulch to prevent soil splash.",
    "Tomato with Late Blight": "Apply fungicide immediately. Remove infected plants. Improve air circulation.",
    "Tomato with Leaf Mold": "Reduce humidity. Improve ventilation. Apply fungicide if needed.",
    "Tomato with Septoria Leaf Spot": "Remove infected leaves. Apply fungicide. Mulch around plants.",
    "Tomato with Spider Mites or Two-spotted Spider Mite": "Spray with water to dislodge mites. Use insecticidal soap or neem oil.",
    "Tomato with Target Spot": "Apply fungicide. Remove infected leaves. Improve air circulation.",
    "Tomato Yellow Leaf Curl Virus": "Remove infected plants. Control whiteflies. Use resistant varieties.",
    "Tomato Mosaic Virus": "Remove infected plants. Disinfect tools. Use virus-free seeds.",
    "Healthy Tomato Plant": "Your tomato plant is healthy! Continue proper watering and support."
}

def get_treatment(disease_name):
    """Get treatment recommendation for a disease"""
    return disease_solutions.get(disease_name, "Treatment information not available. Consult a local agricultural expert.")
