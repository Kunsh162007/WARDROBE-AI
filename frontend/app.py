import streamlit as st
import requests
import json
from datetime import datetime

# ─────────────────────────────────────────────
#  PAGE CONFIGURATION
# ─────────────────────────────────────────────

import os
API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(
    page_title="EcoStyle AI — Sustainable Fashion Intelligence",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  PREMIUM CSS
# ─────────────────────────────────────────────

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ═══ GLOBAL ═══ */
    .main {
        background: linear-gradient(135deg, #0a0a0f 0%, #0d1117 50%, #0a0f1a 100%);
        font-family: 'Inter', sans-serif;
    }
    .stApp {
        background: linear-gradient(135deg, #0a0a0f 0%, #0d1117 50%, #0a0f1a 100%);
    }

    /* ═══ TYPOGRAPHY ═══ */
    h1 {
        background: linear-gradient(135deg, #00FF94 0%, #00D4FF 50%, #7C3AED 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800 !important;
        font-size: 2.8rem !important;
        letter-spacing: -0.02em;
    }
    h2 {
        color: #E2E8F0 !important;
        font-weight: 700 !important;
        font-size: 1.6rem !important;
    }
    h3 {
        color: #94A3B8 !important;
        font-weight: 500 !important;
    }
    p, li, span, label {
        color: #CBD5E1;
    }

    /* ═══ GLASSMORPHISM CARDS ═══ */
    .glass-card {
        background: rgba(15, 23, 42, 0.6);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(100, 200, 255, 0.08);
        border-radius: 16px;
        padding: 28px;
        margin-bottom: 24px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3),
                    inset 0 1px 0 rgba(255, 255, 255, 0.05);
        transition: all 0.3s ease;
    }
    .glass-card:hover {
        border-color: rgba(0, 255, 148, 0.15);
        box-shadow: 0 8px 32px rgba(0, 255, 148, 0.08),
                    inset 0 1px 0 rgba(255, 255, 255, 0.08);
        transform: translateY(-2px);
    }

    /* ═══ ACCENT CARD ═══ */
    .accent-card {
        background: linear-gradient(135deg, rgba(0, 255, 148, 0.08), rgba(0, 212, 255, 0.05));
        backdrop-filter: blur(20px);
        border: 1px solid rgba(0, 255, 148, 0.15);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
    }

    /* ═══ GALLERY ITEM ═══ */
    .gallery-item {
        background: rgba(15, 23, 42, 0.8);
        border: 1px solid rgba(100, 200, 255, 0.08);
        border-radius: 12px;
        padding: 12px;
        text-align: center;
        transition: all 0.3s ease;
        margin-bottom: 12px;
    }
    .gallery-item:hover {
        border-color: rgba(0, 255, 148, 0.3);
        transform: translateY(-4px);
        box-shadow: 0 12px 24px rgba(0, 0, 0, 0.4);
    }

    /* ═══ BUTTONS ═══ */
    .stButton>button {
        background: linear-gradient(135deg, #00FF94 0%, #00D4FF 100%);
        color: #000000;
        border-radius: 12px;
        border: none;
        padding: 12px 28px;
        font-weight: 700;
        font-family: 'Inter', sans-serif;
        font-size: 0.95rem;
        letter-spacing: 0.01em;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 255, 148, 0.2);
    }
    .stButton>button:hover {
        box-shadow: 0 6px 25px rgba(0, 255, 148, 0.35);
        transform: translateY(-1px);
    }

    /* ═══ TABS ═══ */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(15, 23, 42, 0.5);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid rgba(100, 200, 255, 0.06);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        color: #94A3B8;
        font-weight: 500;
        font-family: 'Inter', sans-serif;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(0, 255, 148, 0.15), rgba(0, 212, 255, 0.1));
        color: #00FF94 !important;
        border-bottom: none;
    }

    /* ═══ METRICS ═══ */
    div[data-testid="stMetricValue"] {
        background: linear-gradient(135deg, #00FF94, #00D4FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-family: 'Inter', sans-serif;
    }
    div[data-testid="stMetricLabel"] {
        color: #64748B;
    }

    /* ═══ SIDEBAR ═══ */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1117 0%, #0a0f1a 100%);
        border-right: 1px solid rgba(100, 200, 255, 0.06);
    }

    /* ═══ FILE UPLOADER ═══ */
    .stFileUploader {
        border: 2px dashed rgba(0, 255, 148, 0.2);
        border-radius: 12px;
        padding: 10px;
    }

    /* ═══ PROGRESS BAR ═══ */
    .stProgress > div > div {
        background: linear-gradient(90deg, #00FF94, #00D4FF, #7C3AED);
        border-radius: 10px;
    }

    /* ═══ SELECT BOX & INPUT ═══ */
    .stSelectbox label, .stTextInput label, .stNumberInput label, .stSlider label {
        color: #94A3B8 !important;
        font-weight: 500;
    }

    /* ═══ WEATHER CARD ═══ */
    .weather-card {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.1), rgba(124, 58, 237, 0.05));
        border: 1px solid rgba(0, 212, 255, 0.15);
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
    }
    .weather-day {
        display: inline-block;
        background: rgba(15, 23, 42, 0.6);
        border: 1px solid rgba(100, 200, 255, 0.08);
        border-radius: 8px;
        padding: 8px 12px;
        margin: 4px;
        text-align: center;
        min-width: 90px;
    }

    /* ═══ HERO TAG ═══ */
    .hero-tag {
        display: inline-block;
        background: rgba(0, 255, 148, 0.1);
        color: #00FF94;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        border: 1px solid rgba(0, 255, 148, 0.2);
        margin-right: 6px;
        margin-bottom: 6px;
    }

    /* ═══ STAT BADGE ═══ */
    .stat-badge {
        background: linear-gradient(135deg, rgba(0, 255, 148, 0.06), rgba(0, 212, 255, 0.04));
        border: 1px solid rgba(0, 255, 148, 0.1);
        border-radius: 12px;
        padding: 16px;
        text-align: center;
    }

    /* ═══ ANIMATION ═══ */
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 5px rgba(0, 255, 148, 0.2); }
        50% { box-shadow: 0 0 20px rgba(0, 255, 148, 0.4); }
    }
    .glow-border {
        animation: glow 3s ease-in-out infinite;
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .fade-in {
        animation: fadeIn 0.5s ease-out;
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────────

def api_get(endpoint, params=None):
    """Safe API GET request."""
    try:
        res = requests.get(f"{API_URL}{endpoint}", params=params, timeout=10)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.ConnectionError:
        return None
    except Exception:
        return None


def api_post(endpoint, **kwargs):
    """Safe API POST request."""
    try:
        res = requests.post(f"{API_URL}{endpoint}", timeout=30, **kwargs)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.ConnectionError:
        st.error("⚠️ Cannot connect to backend. Make sure the API server is running on port 8000.")
        return None
    except Exception as e:
        st.error(f"⚠️ API Error: {str(e)}")
        return None


def init_session_state():
    """Initialize session state for user profile persistence."""
    defaults = {
        "user_name": "Eco Warrior",
        "user_age": 24,
        "user_gender": "Neutral",
        "user_style": "Minimalist",
        "onboarded": False,
        "outfit_result": None,
        "trip_plan": None,
        "trip_weather_data": None,
        "user_features": None,  # Brand new feature
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


init_session_state()


# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────

with st.sidebar:
    st.markdown("## 🌿 EcoStyle AI")
    st.markdown("---")

    # User Profile with session persistence
    st.markdown("### 🧬 Your Style DNA")

    user_name = st.text_input("Your Name", value=st.session_state["user_name"], key="name_input")
    st.session_state["user_name"] = user_name

    user_age = st.slider("Age", 16, 80, st.session_state["user_age"], key="age_slider")
    st.session_state["user_age"] = user_age

    user_gender = st.selectbox(
        "Gender Expression",
        ["Female", "Male", "Non-Binary", "Neutral"],
        index=["Female", "Male", "Non-Binary", "Neutral"].index(st.session_state["user_gender"]),
        key="gender_select",
    )
    st.session_state["user_gender"] = user_gender

    style_options = [
        "Minimalist", "Streetwear", "Formal / Corporate",
        "Boho", "Vintage", "Athleisure", "Dark Academia",
        "Cottagecore", "Y2K", "Classic",
    ]
    user_style = st.selectbox(
        "Aesthetic",
        style_options,
        index=style_options.index(st.session_state["user_style"]) if st.session_state["user_style"] in style_options else 0,
        key="style_select",
    )
    st.session_state["user_style"] = user_style

    st.session_state["user_style"] = user_style

    # ─────────────────────────────────────────────
    #  NEW: USER PHOTO ANALYSIS
    # ─────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### 📸 Personal Stylist")
    
    # 1. Upload Photo
    user_photo = st.file_uploader("Upload your photo for analysis (Optional)", type=["jpg", "png"], key="user_photo_upload")
    
    if user_photo and st.button("🤖 Analyze My FEATURES", key="analyze_user_btn"):
        with st.spinner("Analyzing your skin tone & features..."):
            # Call backend
            files = {"file": (user_photo.name, user_photo.getvalue(), user_photo.type)}
            res = api_post("/analyze_user", files=files)
            
            if res and "features" in res:
                st.session_state["user_features"] = res["features"]
                st.success("Analysis Complete!")
                st.balloons()
            else:
                st.error("Could not analyze photo.")

    # 2. Display Result
    if st.session_state.get("user_features"):
        feats = st.session_state["user_features"]
        st.markdown(
            f"""
            <div style="background: rgba(0, 255, 148, 0.05); padding: 10px; border-radius: 10px; border: 1px solid rgba(0, 255, 148, 0.2); font-size: 0.85rem;">
                <strong>Detected Profile:</strong><br>
                🎨 <strong>Skin:</strong> {feats.get('skin_tone', 'Unknown')}<br>
                👁️ <strong>Eyes:</strong> {feats.get('eye_color', 'Unknown')}<br>
                💇 <strong>Hair:</strong> {feats.get('hair_color', 'Unknown')}<br>
                👤 <strong>Face:</strong> {feats.get('face_shape', 'Unknown')}
            </div>
            """, unsafe_allow_html=True
        )
        if feats.get("notes"):
            st.caption(f"💡 *{feats['notes']}*")

    st.markdown("---")

    # Dynamic Stats from backend
    stats = api_get("/stats")
    if stats:
        total = stats.get("total_items", 0)
        co2 = stats.get("co2_saved_kg", 0)
        value = stats.get("estimated_value_usd", 0)

        st.markdown(f"### 📊 {user_name}'s Wardrobe")
        c1, c2 = st.columns(2)
        c1.metric("Items", f"{total}")
        c2.metric("Value", f"${value:,}")

        c3, c4 = st.columns(2)
        c3.metric("CO₂ Saved", f"{co2} kg")
        categories = stats.get("categories", {})
        c4.metric("Categories", f"{len(categories)}")

        # Category breakdown
        if categories and total > 0:
            with st.expander("📦 Category Breakdown"):
                for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
                    pct = count / total * 100
                    st.markdown(f"**{cat.title()}**: {count} ({pct:.0f}%)")

        # Sustainability Score
        st.markdown("### 🌍 Eco Score")
        sustainability = api_get("/sustainability")
        if sustainability and sustainability.get("score", 0) > 0:
            score = sustainability["score"]
            grade = sustainability.get("grade", "?")
            st.progress(min(score / 100, 1.0))
            st.markdown(f"**Grade: {grade}** — {score}/100")

            versatility = sustainability.get("versatility_score", 0)
            st.caption(f"Versatility: {versatility}/100")

            tips = sustainability.get("tips", [])
            if tips:
                with st.expander("💡 Sustainability Tips"):
                    for tip in tips[:3]:
                        st.markdown(f"- {tip}")
        else:
            st.progress(0)
            st.caption("Upload items to calculate your eco score")

        if not st.session_state["onboarded"] and total > 0:
            st.session_state["onboarded"] = True
    else:
        st.markdown("### 📊 Wardrobe Stats")
        st.caption("🔌 Start the backend to see live stats")
        st.metric("Items", "—")

    st.markdown("---")
    st.markdown(
        '<p style="color: #475569; font-size: 0.75rem; text-align: center;">'
        'EcoStyle AI v2.0 · Gemini 2.0 + ResNet50<br>'
        f'Session: {user_name} · {datetime.now().strftime("%b %d, %Y")}'
        '</p>',
        unsafe_allow_html=True,
    )


# ─────────────────────────────────────────────
#  MAIN CONTENT — HERO HEADER
# ─────────────────────────────────────────────

st.title("🌿 EcoStyle AI")
st.markdown(f"#### Welcome back, **{user_name}**! Your Intelligent Fashion Companion")
st.markdown(
    '<span class="hero-tag">🤖 AI-Powered</span>'
    '<span class="hero-tag">♻️ Sustainable</span>'
    '<span class="hero-tag">🧠 Smart Recommendations</span>'
    '<span class="hero-tag">🌤️ Weather-Aware</span>'
    '<span class="hero-tag">✈️ Trip Planner</span>',
    unsafe_allow_html=True,
)
st.markdown("")


# ─────────────────────────────────────────────
#  TABS
# ─────────────────────────────────────────────

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🧥 My Wardrobe",
    "🛍️ Shopping Advisor",
    "👗 Outfit Generator",
    "✈️ Trip Packer",
    "♻️ Donation Detective",
])


# ═══════════════════════════════════════════════
#  TAB 1: WARDROBE — UPLOAD + GALLERY
# ═══════════════════════════════════════════════

with tab1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.header("📸 Digitize Your Closet")
    st.caption("Upload a photo of any clothing item — AI will analyze and tag it automatically.")

    col_up, col_preview = st.columns([1, 1])

    with col_up:
        uploaded = st.file_uploader(
            "Drop or browse a clothing image",
            type=["jpg", "jpeg", "png", "webp"],
            key="wardrobe_upload",
        )
        if uploaded:
            st.image(uploaded, caption="Preview", width=250)

    with col_preview:
        if uploaded and st.button("✨ Digitize & Tag", use_container_width=True, key="digitize_btn"):
            with st.spinner("🤖 Vision AI is analyzing style, fabric, color & pattern..."):
                res = api_post("/upload", files={"file": (uploaded.name, uploaded.getvalue(), uploaded.type)})
                if res and res.get("status") == "success":
                    st.success("🎉 Item digitized and added to your wardrobe!")
                    st.json(res["tags"])
                    st.balloons()
                elif res:
                    st.error(f"Upload failed: {res.get('detail', 'Unknown error')}")
    st.markdown('</div>', unsafe_allow_html=True)

    # ── WARDROBE GALLERY ──
    st.markdown("---")
    st.header("👚 Your Digital Wardrobe")

    wardrobe = api_get("/wardrobe")
    if wardrobe and wardrobe.get("items"):
        items = wardrobe["items"]

        # Summary bar
        st.caption(f"Showing {len(items)} items in your collection")

        # Filter controls
        filter_col1, filter_col2 = st.columns(2)
        with filter_col1:
            all_types = sorted(set(it.get("type", "Unknown") for it in items))
            type_filter = st.multiselect("Filter by type", all_types, key="type_filter")
        with filter_col2:
            all_styles = sorted(set(it.get("style", "Unknown") for it in items))
            style_filter = st.multiselect("Filter by style", all_styles, key="style_filter")

        # Apply filters
        filtered = items
        if type_filter:
            filtered = [it for it in filtered if it.get("type") in type_filter]
        if style_filter:
            filtered = [it for it in filtered if it.get("style") in style_filter]

        if not filtered:
            st.info("No items match the selected filters.")
        else:
            # Display in a responsive grid
            cols_per_row = 4
            for i in range(0, len(filtered), cols_per_row):
                cols = st.columns(cols_per_row)
                for j, col in enumerate(cols):
                    idx = i + j
                    if idx < len(filtered):
                        item = filtered[idx]
                        with col:
                            st.markdown('<div class="gallery-item">', unsafe_allow_html=True)

                            if item.get("image_url"):
                                try:
                                    st.image(f"{API_URL}{item['image_url']}", use_container_width=True)
                                except Exception:
                                    st.markdown("🖼️ *Image unavailable*")
                            else:
                                st.markdown("🖼️ *No image*")

                            item_type = item.get("type", "Unknown")
                            color = item.get("color", "")
                            style = item.get("style", "")
                            season = item.get("season", "")

                            st.markdown(f"**{item_type}**")
                            st.caption(f"{color} · {style}")

                            if season:
                                st.markdown(
                                    f'<span class="hero-tag" style="font-size:0.7rem;">{season}</span>',
                                    unsafe_allow_html=True,
                                )

                            if st.button("🗑️", key=f"del_{item['id']}", help="Remove item"):
                                try:
                                    requests.delete(f"{API_URL}/wardrobe/{item['id']}", timeout=5)
                                    st.rerun()
                                except Exception:
                                    st.error("Could not delete")

                            st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="accent-card">', unsafe_allow_html=True)
        st.markdown("### 👋 Your wardrobe is empty!")
        st.markdown("Upload your first clothing item above to get started. AI will automatically analyze and tag it.")
        st.markdown("")
        st.markdown("**What you'll unlock:**")
        st.markdown("- 🏷️ Auto-classification (type, color, pattern, fabric, style, season)")
        st.markdown("- 🔍 Visual similarity search for smart shopping")
        st.markdown("- 👗 AI outfit recommendations from YOUR closet")
        st.markdown("- 📊 Personalized sustainability tracking")
        st.markdown("- ✈️ Smart travel packing powered by real weather")
        st.markdown('</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════
#  TAB 2: SHOPPING ADVISOR
# ═══════════════════════════════════════════════

with tab2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.header("🧠 Conscious Buying Advisor")
    st.markdown(
        "Snap a photo of something you want to buy — "
        "AI will check if you already own something similar and help you make sustainable choices."
    )

    col_shop, col_result = st.columns([1, 1])

    with col_shop:
        check_file = st.file_uploader(
            "Upload store item photo",
            type=["jpg", "jpeg", "png", "webp"],
            key="shop_upload",
        )
        if check_file:
            st.image(check_file, caption="Potential purchase", width=250)

    with col_result:
        if check_file and st.button("🔍 Check Before You Buy", use_container_width=True, key="check_btn"):
            with st.spinner("Scanning your wardrobe for similar items..."):
                res = api_post("/analyze_purchase", files={"file": (check_file.name, check_file.getvalue(), check_file.type)})
                if res:
                    is_dup = res.get("is_duplicate", False)
                    sim_pct = res.get("similarity_pct", 0)

                    if is_dup:
                        st.error(f"🚨 {res['verdict']}")
                        st.metric("Similarity", f"{sim_pct}%", delta="High Redundancy", delta_color="inverse")
                        st.markdown(
                            '<div class="accent-card">'
                            '<strong>💰 Potential Savings:</strong> ~$30-50 by not buying this item<br>'
                            '<strong>🌍 CO₂ Prevented:</strong> ~8.2 kg'
                            '</div>',
                            unsafe_allow_html=True,
                        )
                    elif sim_pct > 50:
                        st.warning(f"⚠️ {res['verdict']}")
                        st.metric("Similarity", f"{sim_pct}%", delta="Moderate Match", delta_color="off")
                    else:
                        st.balloons()
                        st.success(f"{res['verdict']}")
                        st.metric("Uniqueness", f"{100 - sim_pct}%", delta="Great Addition!")

                    with st.expander("🌍 Environmental Impact", expanded=is_dup):
                        st.info(res.get("co2_impact", ""))
                        st.markdown(
                            "**Did you know?** Each garment produces an average of "
                            "8.2 kg of CO₂ during manufacturing. Reusing what you own "
                            "is the most sustainable choice. 🌱"
                        )
    st.markdown('</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════
#  TAB 3: OUTFIT GENERATOR
# ═══════════════════════════════════════════════

with tab3:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.header("👗 AI Outfit Generator")
    st.caption("Tell us the occasion and weather — AI will curate the perfect outfit from your wardrobe.")

    col_input, col_outfit = st.columns([1, 2])

    with col_input:
        occasion = st.selectbox("🎯 Occasion", [
            "Casual Day Out", "Office / Work", "Date Night",
            "Party / Night Out", "Wedding / Formal Event",
            "Job Interview", "Outdoor / Hiking", "Gym / Workout",
            "Travel Day", "Coffee with Friends",
        ], key="occasion_select")
        weather_outfit = st.selectbox("🌤️ Weather", [
            "Sunny & Warm", "Cool & Breezy", "Rainy",
            "Cold & Snowy", "Hot & Humid", "Variable",
        ], key="weather_outfit_select")

        st.markdown(
            f'<div class="weather-card">'
            f'<strong>Your Profile:</strong><br>'
            f'🎨 {user_style} · 🎂 {user_age}y · {user_gender}'
            f'</div>',
            unsafe_allow_html=True,
        )

        if st.button("✨ Generate Outfit", use_container_width=True, key="outfit_btn"):
            with st.spinner(f"Curating a {user_style} outfit for {occasion}..."):
                res = api_post(
                    "/recommend",
                    params={
                        "occasion": occasion,
                        "weather": weather_outfit,
                        "age": user_age,
                        "gender": user_gender,
                        "style": user_style,
                        "user_features": json.dumps(st.session_state.get("user_features", {})) if st.session_state.get("user_features") else None
                    },
                )
                if res:
                    st.session_state["outfit_result"] = res

    with col_outfit:
        if st.session_state.get("outfit_result"):
            res = st.session_state["outfit_result"]
            st.markdown('<div class="fade-in">', unsafe_allow_html=True)
            st.markdown("### 🎨 Your AI-Curated Outfit")
            st.markdown(res.get("outfit", "No outfit generated"))

            with st.expander("💡 Stylist's Explanation", expanded=True):
                st.markdown(res.get("explanation", ""))
            
            st.toast("✨ Outfit Curated Successfully!", icon="👗")
            st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════
#  TAB 4: TRIP PACKER (with Weather API)
# ═══════════════════════════════════════════════

with tab4:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.header("✈️ Smart Capsule Packer")
    st.caption("AI creates a minimal, versatile packing list — now powered by **real weather data** 🌤️")

    col_trip_input, col_plan = st.columns([1, 2])

    with col_trip_input:
        dest = st.text_input("📍 Destination", "Paris", key="trip_dest")
        days = st.number_input("📅 Duration (days)", min_value=1, max_value=30, value=5, key="trip_days")

        # Fetch real weather for the destination
        weather_data = None
        weather_summary = None

        if dest:
            if st.button("🌤️ Fetch Real Weather", use_container_width=True, key="fetch_weather_btn"):
                with st.spinner(f"Getting weather forecast for {dest}..."):
                    weather_data = api_get("/weather", params={"city": dest, "days": days})
                    if weather_data:
                        st.session_state["trip_weather_data"] = weather_data
                    else:
                        st.warning(f"Could not fetch weather for '{dest}'. You can select manually below.")

        # Display fetched weather
        if st.session_state.get("trip_weather_data"):
            wd = st.session_state["trip_weather_data"]
            weather_summary = wd.get("summary", "Variable")
            city_name = wd.get("city", dest)
            country = wd.get("country", "")
            current = wd.get("current", {})

            st.markdown(
                f'<div class="weather-card">'
                f'<strong>📍 {city_name}, {country}</strong><br>'
                f'Now: {current.get("temp_c", "?")}°C, {current.get("description", "")}<br>'
                f'Forecast: <strong>{weather_summary}</strong>'
                f'</div>',
                unsafe_allow_html=True,
            )

            # Show daily breakdown
            daily = wd.get("daily", [])
            if daily:
                with st.expander("📅 Day-by-Day Forecast"):
                    for day in daily[:days]:
                        st.markdown(
                            f"**{day['date']}**: {day.get('description', '?')} "
                            f"({day.get('temp_min', '?')}°–{day.get('temp_max', '?')}°C)"
                        )

        # Manual weather fallback
        w_manual = st.selectbox("🌤️ Weather (manual override)", [
            "Use fetched weather ☝️" if weather_summary else "Sunny & Warm",
            "Sunny & Warm", "Rainy & Cool", "Snowy & Cold",
            "Variable / Mixed", "Hot & Tropical",
        ], key="trip_weather_manual")

        # Determine final weather to use
        if w_manual == "Use fetched weather ☝️" and weather_summary:
            final_weather = weather_summary
        elif w_manual != "Use fetched weather ☝️":
            final_weather = w_manual
        else:
            final_weather = "Variable"

        if st.button("🧳 Generate Packing Plan", use_container_width=True, key="trip_btn"):
            with st.spinner(f"AI Stylist is designing a {user_style} capsule wardrobe for {dest}..."):
                res = api_post(
                    "/plan_trip",
                    params={
                        "destination": dest,
                        "duration": days,
                        "weather": final_weather,
                        "age": user_age,
                        "gender": user_gender,
                        "style": user_style,
                    },
                )
                if res:
                    st.session_state["trip_plan"] = res.get("plan", "No plan generated")

    with col_plan:
        if st.session_state.get("trip_plan"):
            st.markdown('<div class="fade-in">', unsafe_allow_html=True)
            st.markdown("### 📋 Your Capsule Wardrobe Plan")
            st.markdown(st.session_state["trip_plan"])
            st.markdown('</div>', unsafe_allow_html=True)
            st.snow()

    st.markdown('</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════
#  TAB 5: DONATION DETECTIVE
# ═══════════════════════════════════════════════

with tab5:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.header("♻️ The Donation Detective")
    st.markdown(
        f"Your style goal: **{user_style}**. "
        "Let's find items in your wardrobe that don't match — and give them a second life!"
    )

    st.markdown('<div class="accent-card">', unsafe_allow_html=True)
    st.markdown("**How it works:**")
    st.markdown(
        "1. 🔍 AI scans every item in your wardrobe\n"
        "2. 🧠 Compares each item against your stated style preference\n"
        "3. ♻️ Suggests items to donate with reasons and environmental impact"
    )
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("🕵️ Scan Wardrobe for Mismatches", use_container_width=True, key="donate_btn"):
        with st.spinner("Analyzing your wardrobe against your style goals..."):
            res = api_post("/detect_donations", params={"style": user_style})
            if res:
                st.markdown('<div class="fade-in">', unsafe_allow_html=True)
                st.markdown("### 🔍 Detective's Report")
                st.markdown(res.get("suggestions", "No suggestions available"))

                st.markdown("---")
                st.success(
                    "🌍 **Every donated item extends its lifecycle by an average of 2.2 years** "
                    "and prevents ~8.2 kg of CO₂ from entering the atmosphere!"
                )
                st.balloons()
                st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
