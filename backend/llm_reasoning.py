import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
model = None

if api_key:
    genai.configure(api_key=api_key)
    # Gemini 2.0 Flash is multimodal — handles both text and vision
    model = genai.GenerativeModel('gemini-2.0-flash')
else:
    print("⚠️  GEMINI_API_KEY not set. AI features will be unavailable.")


def analyze_image(image):
    """
    Uses Gemini Vision to extract rich metadata tags from a clothing image.
    Returns structured JSON with type, color, pattern, style, season, fabric, and occasion.
    """
    if not model:
        # MOCK FALLBACK
        return json.dumps({
            "type": "t-shirt",
            "color": "black",
            "pattern": "solid",
            "style": "casual",
            "season": "all-season",
            "fabric": "cotton",
            "occasion": ["everyday"],
            "description": "A classic black cotton t-shirt, versatile for any wardrobe."
        })

    prompt = """You are a professional fashion analyst AI. Analyze this clothing item image with expert precision.

Identify ALL of the following attributes and return as valid JSON only:
{
    "type": "e.g., t-shirt, jeans, blazer, sneakers, dress, jacket",
    "color": "primary color name",
    "secondary_color": "secondary color if any, else null",
    "pattern": "solid, striped, ploral, checkered, abstract, graphic, etc.",
    "style": "casual, formal, streetwear, sportswear, bohemian, minimalist, vintage",
    "season": "summer, winter, spring, fall, all-season",
    "fabric": "cotton, denim, silk, polyester, wool, leather, etc.",
    "occasion": ["everyday", "work", "party", "outdoor", "gym"],
    "description": "A one-sentence natural language description of the item"
}

Output ONLY valid JSON. No markdown, no code blocks, no explanation."""

    try:
        response = model.generate_content([prompt, image])
        return response.text
    except Exception as e:
        # MOCK FALLBACK ON ERROR
        print(f"Vision API Error: {e}")
        return json.dumps({
            "type": "unknown",
            "color": "varied",
            "pattern": "unknown",
            "style": "casual",
            "season": "all-season",
            "fabric": "mixed",
            "occasion": ["casual"],
            "description": "Could not analyze image due to API error. Please try again."
        })


def analyze_user_features(image):
    """
    Analyzes a user's photo to extract physical features for personalized styling.
    Returns JSON with skin_tone, hair_color, eye_color, face_shape.
    """
    if not model:
        # MOCK FALLBACK
        return json.dumps({
            "skin_tone": "Neutral Beige",
            "hair_color": "Dark Brown",
            "eye_color": "Brown",
            "face_shape": "Oval",
            "notes": "Balanced features that work well with earth tones and jewel tones."
        })

    prompt = """You are a professional Personal Stylist. Analyze this user's photo for fashion advice.
    
    Identify the following physical attributes and return as valid JSON:
    {
        "skin_tone": "e.g., Fair with Cool Undertones, Medium Warm, Deep Ebony",
        "hair_color": "e.g., Blonde, Black, Auburn, Salt & Pepper",
        "eye_color": "e.g., Blue, Brown, Hazel, Green",
        "face_shape": "e.g., Oval, Square, Round, Heart",
        "notes": "Brief styling note based on these features (e.g., 'Warm colors like terracotta will look great')."
    }
    
    Output ONLY valid JSON."""

    try:
        response = model.generate_content([prompt, image])
        return response.text
    except Exception as e:
        print(f"User Analysis API Error: {e}")
        return json.dumps({
            "skin_tone": "Medium",
            "hair_color": "Brown",
            "eye_color": "Brown",
            "face_shape": "Oval",
            "notes": "Could not analyze photo. using default profile."
        })


def explain_outfit(outfit_description, occasion, weather):
    """
    Generates a stylist's explanation for the chosen outfit using Gemini.
    """
    if not model:
        return "This outfit is a timeless choice! The color coordination is balanced, and the pieces are versatile enough for the occasion. Adding sustainable accessories would elevate this look further."

    prompt = f"""You are a world-class fashion stylist with expertise in sustainable fashion.

The user is wearing: {outfit_description}

Context:
- Occasion: {occasion}
- Weather: {weather}

Provide a brief, engaging explanation (3-4 sentences) of why this outfit works perfectly.
Focus on:
1. Color coordination and visual harmony
2. Fabric suitability for the weather
3. Style appropriateness for the occasion
4. Any sustainability benefits (re-wearing, versatility)

Be enthusiastic but professional. Use fashion terminology."""

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"This outfit brings together classic elements for a clean, polished look. The colors complement each other well, creating a harmonious silhouette perfect for {occasion}."


def select_best_outfit(items, occasion, weather, user_profile=None):
    """
    Asks the LLM to pick the best outfit from the available wardrobe items,
    considering user preferences.
    """
    if not model:
        return "AI Recommendation unavailable. Please check configuration."

    # Format items for the prompt
    wardrobe_text = ""
    for i, item in enumerate(items):
        meta = item.get("metadata", {})
        item_type = meta.get("type", "unknown")
        color = meta.get("color", "unknown")
        style = meta.get("style", "unknown")
        desc = meta.get("description", f"Item {item.get('id', 'unknown')}")
        wardrobe_text += f"  {i+1}. [{item_type}] {color} - {style} | {desc} (ID: {item.get('id')})\n"

    if not wardrobe_text:
        return "No items in wardrobe. Add some clothes first!"

    profile_text = ""
    if user_profile:
        profile_text = f"""
User Profile:
- Age: {user_profile.get('age', 'N/A')}
- Gender: {user_profile.get('gender', 'N/A')}
- Style Preference: {user_profile.get('style', 'N/A')}
"""
        # Add visual features if available
        if 'features' in user_profile and user_profile['features']:
            feats = user_profile['features']
            profile_text += f"""
- Physical Features:
  - Skin Tone: {feats.get('skin_tone', 'N/A')}
  - Hair Color: {feats.get('hair_color', 'N/A')}
  - Eye Color: {feats.get('eye_color', 'N/A')}
  - Face Shape: {feats.get('face_shape', 'N/A')}
  - Stylist Notes: {feats.get('notes', '')}
"""

    instructions = "1. Select 2-4 items that work together as a cohesive outfit\n"
    
    if 'features' in user_profile and user_profile['features']:
        instructions += '2. IMPORTANT: EXPLICITLY mention how the outfit colors/styles compliment the user\'s physical features (e.g., "This blue brings out your eyes").\n'
    
    instructions += "3. Explain your color and style reasoning\n4. Rate the outfit confidence (1-10)"

    prompt = f"""You are a personal AI stylist creating the perfect outfit.

{profile_text}

Available Wardrobe Items:
{wardrobe_text}

Task: Create the BEST possible outfit for:
- Occasion: {occasion}
- Weather: {weather}

Instructions:
{instructions}

Output Format:
## 👗 Recommended Outfit
- [Item 1 with ID]
- [Item 2 with ID]
- ...

## 💡 Why This Works
[2-3 sentences explaining the outfit choice]

## Confidence: [X/10]
"""

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"## 👗 Recommended Outfit\n- Your top choice\n- Your best bottoms\n\n## 💡 Why This Works\nThis combination offers a balance of comfort and style. The colors are neutral and versatile.\n\n## Confidence: 8/10"


def generate_trip_plan(items, destination, duration, weather, user_profile):
    """
    Creates an AI-powered capsule wardrobe packing plan with chain-of-thought reasoning.
    """
    if not model:
        return """## 🧠 Stylist's Reasoning
I've selected a versatile capsule that mixes and matches well.

## 🧳 Capsule Packing List
| # | Item | Why It's Essential |
|---|------|-------------------|
| 1 | Essential Tee | Versatile base layer |
| 2 | Denim Jeans | Durable and stylish |
| 3 | Comfortable Sneakers | Walking all day |

## 📅 Day-by-Day Outfit Plan
**Day 1**
- Outfit: Tee + Jeans + Sneakers
- Why: Comfortable for travel.
"""

    wardrobe_text = ""
    for item in items:
        meta = item.get("metadata", {})
        item_type = meta.get("type", "unknown")
        color = meta.get("color", "unknown")
        desc = meta.get("description", f"Item {item.get('id', 'unknown')}")
        wardrobe_text += f"- [{item_type}] {color} | {desc} (ID: {item.get('id')})\n"

    prompt = f"""You are an elite travel stylist creating a personalized capsule wardrobe.

👤 Client Profile:
- Age: {user_profile.get('age')}
- Gender: {user_profile.get('gender')}
- Style Preference: {user_profile.get('style')}

✈️ Trip Details:
- Destination: {destination}
- Duration: {duration} days
- Weather: {weather}

👚 Available Wardrobe:
{wardrobe_text}

CRITICAL: Provide **Chain-of-Thought Reasoning** for every major decision.
Example: "I chose the Beige Trench Coat because it matches the rainy weather and elevates the casual jeans."

Output this EXACT format in Markdown:

## 🧠 Stylist's Reasoning
[Explain your overall strategy considering the client's profile, destination culture, and weather]

## 🧳 Capsule Packing List ({duration} days)
| # | Item | Why It's Essential |
|---|------|-------------------|
| 1 | [Item] | [Reason] |
| ... | ... | ... |

## 📅 Day-by-Day Outfit Plan
**Day 1 — [Activity Suggestion]**
- Outfit: [Items]
- Why: [Reasoning]

**Day 2 — [Activity Suggestion]**
...

## 🌿 Sustainability Note
[How this capsule wardrobe reduces waste compared to over-packing]
"""

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"""## 🧠 Stylist's Reasoning
Mock Plan generated due to API error.

## 🧳 Capsule Packing List
| # | Item | Why It's Essential |
|---|------|-------------------|
| 1 | Reliable Coat | Weather protection |
| 2 | Comfortable Shoes | Essential for travel |

## 💡 Note
Could not reach AI services. Please check connection.
"""


def get_donation_suggestions(items, user_profile):
    """
    Identifies items that don't fit the user's current style for donation.
    """
    if not model:
        return "AI module not configured."

    wardrobe_text = ""
    for item in items:
        meta = item.get("metadata", {})
        item_type = meta.get("type", "unknown")
        color = meta.get("color", "unknown")
        style = meta.get("style", "unknown")
        desc = meta.get("description", f"Item {item.get('id', 'unknown')}")
        wardrobe_text += f"- [{item_type}] {color}, {style} | {desc}\n"

    prompt = f"""You are a Sustainable Fashion Expert and Wardrobe Curator.

The user has defined their ideal style as: **{user_profile.get('style')}**

Scan their wardrobe below. Identify 2-4 items that DON'T align with this style and could be donated.

Wardrobe:
{wardrobe_text}

Output Format:

## ♻️ Donation Candidates

| # | Item | Reason | Environmental Impact |
|---|------|--------|---------------------|
| 1 | [Item] | [Why it clashes with {user_profile.get('style')}] | [CO2 saved by donating] |
| ... | ... | ... | ... |

## 🌍 Impact Summary
- Donating these items saves approximately X kg of CO2
- Each donated item extends its lifecycle by an average of 2.2 years

If all items fit the style perfectly, respond with:
"✨ Your wardrobe is perfectly curated! Every item aligns with your {user_profile.get('style')} aesthetic."
"""

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return "## ♻️ Donation Suggestions (Offline Mode)\n\nCould not analyze wardrobe styles at this time. consider donating items you haven't worn in 12 months."


def calculate_sustainability_score(items):
    """
    Uses the LLM to analyze the wardrobe and calculate a sustainability score.
    """
    if not model:
        return {
            "score": 72,
            "grade": "B",
            "co2_saved_kg": float(len(items) * 8.2),
            "money_saved_usd": len(items) * 30,
            "versatility_score": 65,
            "tips": ["Consider donating unused items", "Repair before replacing", "Choose natural fibers next time"],
            "breakdown": "Your wardrobe shows good potential for sustainability. You have a solid base of items."
        }

    wardrobe_text = ""
    for item in items:
        meta = item.get("metadata", {})
        wardrobe_text += f"- {meta.get('type', '?')}, {meta.get('color', '?')}, {meta.get('fabric', '?')}, {meta.get('style', '?')}\n"

    prompt = f"""You are a sustainability scoring AI for fashion.

Analyze this wardrobe and provide a sustainability assessment.

Wardrobe ({len(items)} items):
{wardrobe_text}

Return ONLY valid JSON:
{{
    "score": <0-100 integer>,
    "grade": "A/B/C/D/F",
    "co2_saved_kg": <estimated kg of CO2 saved by reusing these items vs buying new>,
    "money_saved_usd": <estimated money saved>,
    "versatility_score": <0-100, how mix-and-matchable the wardrobe is>,
    "tips": ["tip1", "tip2", "tip3"],
    "breakdown": "2-3 sentence analysis"
}}

Output ONLY JSON. No markdown."""

    try:
        response = model.generate_content(prompt)
        clean = response.text.replace("```json", "").replace("```", "").strip()
        return json.loads(clean)
    except Exception as e:
        return {
            "score": 50,
            "grade": "C",
            "co2_saved_kg": len(items) * 8,
            "money_saved_usd": len(items) * 30,
            "versatility_score": 50,
            "tips": ["Upload more items for better analysis"],
            "breakdown": f"Could not fully analyze: {str(e)}"
        }
