from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from PIL import Image
import io
import json
import os

from vision import extract_features
from embeddings import store_embedding, search_similar
from storage import save_image_file, get_all_items, get_wardrobe_stats, delete_item, get_item_count
from recommender import recommend_outfit
from llm_reasoning import (
    explain_outfit,
    analyze_image,
    generate_trip_plan,
    get_donation_suggestions,
    calculate_sustainability_score,
    analyze_user_features,
)
from weather import get_weather_forecast

app = FastAPI(
    title="EcoStyle AI API",
    description="AI-Powered Sustainable Wardrobe Management",
    version="2.0.0",
)

# CORS — allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve uploaded images as static files
UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")


# ─────────────────────────────────────────────
#  WARDROBE MANAGEMENT
# ─────────────────────────────────────────────

@app.post("/upload")
async def upload_cloth(file: UploadFile):
    """
    Upload a clothing item → Vision AI extracts features & LLM auto-tags it.
    """
    try:
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data))

        # 1. Save the image file for gallery display
        image_filename = save_image_file(image_data, file.filename or "item.jpg")

        # 2. Vision: Extract visual features (2048-dim embedding)
        features = extract_features(image)

        # 3. LLM: Analyze image to get rich metadata tags
        metadata_json = analyze_image(image)
        try:
            clean_json = metadata_json.replace("```json", "").replace("```", "").strip()
            metadata = json.loads(clean_json)
        except (json.JSONDecodeError, AttributeError):
            metadata = {"description": str(metadata_json)}

        # 4. Store embedding + metadata + image reference
        item_id = store_embedding(features, metadata, image_filename)

        return {
            "status": "success",
            "message": "Clothing item digitized and tagged! 🎉",
            "item_id": item_id,
            "image_url": f"/uploads/{image_filename}",
            "tags": metadata,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@app.get("/wardrobe")
def get_wardrobe():
    """
    Returns all wardrobe items with metadata and image URLs for gallery display.
    """
    items = get_all_items()
    gallery = []
    for item in items:
        meta = item.get("metadata", {})
        image_file = meta.get("image_filename", "")
        gallery.append({
            "id": item["id"],
            "image_url": f"/uploads/{image_file}" if image_file else None,
            "type": meta.get("type", "Unknown"),
            "color": meta.get("color", "Unknown"),
            "style": meta.get("style", "Unknown"),
            "pattern": meta.get("pattern", ""),
            "season": meta.get("season", ""),
            "fabric": meta.get("fabric", ""),
            "description": meta.get("description", "No description"),
        })
    return {"items": gallery, "total": len(gallery)}


@app.delete("/wardrobe/{item_id}")
def remove_item(item_id: str):
    """Delete a clothing item from the wardrobe."""
    success = delete_item(item_id)
    if success:
        return {"status": "success", "message": "Item removed from wardrobe"}
    raise HTTPException(status_code=404, detail="Item not found")


# ─────────────────────────────────────────────
#  ANALYTICS & STATS
# ─────────────────────────────────────────────

@app.get("/stats")
def get_stats():
    """
    Returns real-time wardrobe statistics and sustainability metrics.
    """
    return get_wardrobe_stats()


@app.get("/sustainability")
def get_sustainability():
    """
    AI-powered sustainability score for the entire wardrobe.
    """
    items = get_all_items()
    if not items:
        return {
            "score": 0,
            "grade": "N/A",
            "co2_saved_kg": 0,
            "money_saved_usd": 0,
            "versatility_score": 0,
            "tips": ["Start by uploading your wardrobe items!"],
            "breakdown": "No items to analyze yet.",
        }
    return calculate_sustainability_score(items)


# ─────────────────────────────────────────────
#  USER ANALYSIS (PERSONAL STYLIST)
# ─────────────────────────────────────────────

@app.post("/analyze_user")
async def analyze_user(file: UploadFile):
    """
    Analyzes a user's photo to extract physical features (skin tone, face shape, etc.).
    """
    try:
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data))
        
        # Analyze user features using Gemini Vision
        features_json = analyze_user_features(image)
        try:
            clean_json = features_json.replace("```json", "").replace("```", "").strip()
            features = json.loads(clean_json)
        except (json.JSONDecodeError, AttributeError):
            features = {"error": "Could not parse analysis results"}

        return {"features": features}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


# ─────────────────────────────────────────────
#  SHOPPING ADVISOR
# ─────────────────────────────────────────────

@app.post("/analyze_purchase")
async def analyze_purchase(file: UploadFile):
    """
    Smart Shopping Advisor: checks if you already own something similar.
    Promotes sustainable consumption.
    """
    try:
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data))

        # Get embedding of the potential new item
        features = extract_features(image)

        # Check similar items in wardrobe
        similar_items = search_similar(features)

        # Determine similarity verdict
        warning = None
        similarity_pct = 0

        if similar_items and similar_items[0]["distance"] < 0.15:
            similarity_pct = round((1 - similar_items[0]["distance"]) * 100)
            warning = f"🚨 Sustainability Alert: You own a {similarity_pct}% similar item!"
        elif similar_items and similar_items[0]["distance"] < 0.3:
            similarity_pct = round((1 - similar_items[0]["distance"]) * 100)
            warning = f"⚠️ Heads up: You have a somewhat similar item ({similarity_pct}% match)"

        return {
            "verdict": warning or "✅ Green light! This looks unique in your wardrobe.",
            "similarity_pct": similarity_pct,
            "is_duplicate": similar_items[0]["distance"] < 0.15 if similar_items else False,
            "similar_item": similar_items[0] if similar_items else None,
            "co2_impact": "Buying this adds ~8.2 kg of CO2. Consider if you truly need it.",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


# ─────────────────────────────────────────────
#  OUTFIT RECOMMENDATION
# ─────────────────────────────────────────────

@app.post("/recommend")
def recommend(
    occasion: str,
    weather: str,
    age: int = 25,
    gender: str = "Neutral",
    style: str = "Casual",
    user_features: str = None,  # JSON string of user features
):
    """
    AI-powered outfit recommendation based on occasion, weather, and user preferences.
    """
    items = get_all_items()
    if not items:
        return {
            "outfit": "Your wardrobe is empty! Upload some items first.",
            "explanation": "Start by digitizing your clothes in the 'My Wardrobe' tab.",
        }

    # Parse user features if provided
    features_dict = {}
    if user_features:
        try:
            features_dict = json.loads(user_features)
        except:
            pass

    user_profile = {
        "age": age, 
        "gender": gender, 
        "style": style,
        "features": features_dict
    }
    outfit = recommend_outfit(items, occasion, weather, user_profile)
    explanation = explain_outfit(outfit, occasion, weather)

    return {"outfit": outfit, "explanation": explanation}


# ─────────────────────────────────────────────
#  TRIP PLANNER
# ─────────────────────────────────────────────

@app.post("/plan_trip")
def plan_trip(
    destination: str,
    duration: int,
    weather: str,
    age: int = 25,
    gender: str = "Neutral",
    style: str = "Casual",
):
    """
    Generates a personalized capsule wardrobe packing plan with AI reasoning.
    """
    items = get_all_items()
    if not items:
        return {"plan": "Your wardrobe is empty! Upload some items first to get a packing plan."}

    user_profile = {"age": age, "gender": gender, "style": style}
    plan = generate_trip_plan(items, destination, duration, weather, user_profile)
    return {"plan": plan}


# ─────────────────────────────────────────────
#  DONATION DETECTIVE
# ─────────────────────────────────────────────

@app.post("/detect_donations")
def detect_donations(style: str):
    """
    Identifies wardrobe items that don't match the user's style — candidates for donation.
    """
    items = get_all_items()
    if not items:
        return {"suggestions": "Your wardrobe is empty! Nothing to analyze yet."}

    user_profile = {"style": style}
    suggestions = get_donation_suggestions(items, user_profile)
    return {"suggestions": suggestions}


# ─────────────────────────────────────────────
#  WEATHER
# ─────────────────────────────────────────────

@app.get("/weather")
def get_weather(city: str, days: int = 5):
    """
    Get real-time weather forecast for a city.
    Uses Open-Meteo API (free, no key required).
    """
    forecast = get_weather_forecast(city, days)
    if forecast:
        return forecast
    raise HTTPException(status_code=404, detail=f"Could not find weather data for '{city}'")


# ─────────────────────────────────────────────
#  HEALTH CHECK
# ─────────────────────────────────────────────

@app.get("/")
def health_check():
    """API health check."""
    return {
        "status": "online",
        "app": "EcoStyle AI",
        "version": "2.0.0",
        "wardrobe_items": get_item_count(),
    }
