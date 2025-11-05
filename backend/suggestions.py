# A simple dictionary to map disease names to remedies
# In a real app, this would come from a database.
# Keys should be the exact class names from your model.

REMEDY_SUGGESTIONS = {
    "default": "Check local agricultural guides for approved fungicides and ensure proper plant spacing for better air circulation.",
    
    # --- Apple ---
    "Apple___Apple_scab": "Apply fungicides (e.g., captan, mancozeb) starting at green tip. Rake and destroy fallen leaves in autumn.",
    "Apple___Black_rot": "Prune out dead or cankered branches. Apply fungicides during the growing season. Remove mummified fruit.",
    "Apple___Cedar_apple_rust": "Apply fungicides from pink bud to petal fall. Remove nearby cedar trees (if practical) which act as an alternate host.",
    "Apple___healthy": "Your apple tree appears healthy. Continue good watering, fertilization, and pruning practices.",
    
    # --- Cherry ---
    "Cherry_(including_sour)___Powdery_mildew": "Apply fungicides (e.g., sulfur, potassium bicarbonate) at first sign of disease. Prune for better air circulation.",
    "Cherry_(including_sour)___healthy": "Your cherry tree appears healthy. Ensure proper watering and monitor for pests.",

    # --- Corn (Maize) ---
    "Corn_(maize)___Cercospora_leaf_spot_Gray_leaf_spot": "Use resistant hybrids. Apply fungicides when disease is present. Practice crop rotation and tillage.",
    "Corn_(maize)___Common_rust_": "Most hybrids are resistant. Fungicides are usually not economical but can be used if severe on sweet corn.",
    "Corn_(maize)___Northern_Leaf_Blight": "Use resistant hybrids. Practice crop rotation and manage residue. Fungicides may be needed.",
    "Corn_(maize)___healthy": "Your corn appears healthy. Continue with standard nutrient and water management.",

    # --- Grape ---
    "Grape___Black_rot": "Apply fungicides during the growing season. Prune vines for air circulation. Remove mSelected mummified berries.",
    "Grape___Esca_(Black_Measles)": "No effective chemical control. Prune out dead wood. Good vineyard management is key.",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": "Generally minor. Fungicides for other diseases (like black rot) usually control it.",
    "Grape___healthy": "Your grape vine appears healthy. Continue proper pruning and care.",

    # --- Peach ---
    "Peach___Bacterial_spot": "Apply copper-based bactericides in fall or spring. Use resistant varieties. Maintain tree vigor.",
    "Peach___healthy": "Your peach tree appears healthy. Monitor for peach tree borer and continue standard care.",

    # --- Pepper, bell ---
    "Pepper,_bell___Bacterial_spot": "Use disease-free seed. Apply copper-based sprays. Rotate crops and remove infected plant debris.",
    "Pepper,_bell___healthy": "Your bell pepper plant appears healthy. Ensure consistent watering to prevent blossom-end rot.",

    # --- Potato ---
    "Potato___Early_blight": "Apply fungicides (e.g., chlorothalonil) preventatively. Rotate crops. Destroy infected vines after harvest.",
    "Potato___Late_blight": "Apply fungicides preventatively, especially in cool, wet weather. Use certified seed potatoes. Destroy cull piles.",
    "Potato___healthy": "Your potato plant appears healthy. Continue hilling soil around the plants to protect tubers.",

    # --- Strawberry ---
    "Strawberry___Leaf_scorch": "Use resistant varieties. Apply fungicides. Remove old leaves after harvest.",
    "Strawberry___healthy": "Your strawberry plant appears healthy. Use mulch to keep fruit off the soil.",
    
    # --- Tomato ---
    "Tomato___Bacterial_spot": "Use disease-free seed. Apply copper-based bactericides. Avoid overhead watering. Rotate crops.",
    "Tomato___Early_blight": "Apply fungicides (e.g., chlorothalonil). Mulch plants and use stakes. Water at the base.",
    "Tomato___Late_blight": "Apply fungicides preventatively, especially in cool, wet weather. Destroy infected plants.",
    "Tomato___Leaf_Mold": "Improve air circulation. Water at the base. Apply fungicides. Use resistant varieties.",
    "Tomato___Septoria_leaf_spot": "Apply fungicides. Remove infected lower leaves. Water at the base. Mulch.",
    "Tomato___Spider_mites_Two-spotted_spider_mite": "Apply miticides or insecticidal soap. Increase humidity. Introduce predatory mites.",
    "Tomato___Target_Spot": "Apply fungicides. Improve air circulation. Remove infected debris.",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": "Control whiteflies (the vector) with insecticides or row covers. Remove infected plants.",
    "Tomato___Tomato_mosaic_virus": "No cure. Remove and destroy infected plants. Wash hands and tools. Use resistant varieties.",
    "Tomato___healthy": "Your tomato plant appears healthy. Continue consistent watering and fertilization."
}


def get_suggestion(disease_name: str):
    """
    Returns a suggestion for a given disease name.
    """
    return REMEDY_SUGGESTIONS.get(disease_name, REMEDY_SUGGESTIONS["default"])