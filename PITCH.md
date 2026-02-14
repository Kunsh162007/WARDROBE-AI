# EcoStyle AI — Pitch Deck

---

## 🌍 The Problem

<div style="text-align: center; padding: 20px;">

### The Fashion Industry Is the **2nd Largest Polluter** on Earth

</div>

| Statistic | Impact |
|-----------|--------|
| 🗑️ **92 million tons** | of textile waste produced annually |
| 💧 **2,700 liters** | of water to make ONE cotton t-shirt |
| 👚 **Only 20%** | of our wardrobe gets worn regularly |
| 💰 **$460 billion** | worth of clothing discarded yearly |

> The average person buys **68 items per year** but wears most of them **fewer than 7 times**.

---

## 💡 Our Solution — EcoStyle AI

**An AI-powered wardrobe management system that makes your existing wardrobe smarter — not bigger.**

EcoStyle AI uses **computer vision + generative AI** to:

1. **Digitize** your physical wardrobe into an intelligent digital closet
2. **Prevent** redundant purchases with visual similarity detection
3. **Recommend** outfits from items you already own
4. **Plan** capsule wardrobes for trips with AI reasoning
5. **Identify** donation candidates to extend clothing lifecycle

> **Our mission:** Reduce textile waste by helping people maximize what they already own.

---

## 🤖 The Technology

```
┌──────────────────────────────────────────────┐
│              USER UPLOADS PHOTO              │
└────────────────────┬─────────────────────────┘
                     │
          ┌──────────▼──────────┐
          │   ResNet50 (PyTorch) │  ← 2048-dim visual embeddings
          └──────────┬──────────┘
                     │
     ┌───────────────┼───────────────┐
     ▼               ▼               ▼
┌─────────┐   ┌───────────┐   ┌───────────┐
│ ChromaDB │   │ Gemini 2.0 │   │ Open-Meteo │
│ (Vector  │   │   Flash    │   │ (Weather)  │
│ Search)  │   │ (Analysis) │   │            │
└────┬─────┘   └─────┬─────┘   └─────┬──────┘
     │               │               │
     └───────────────┼───────────────┘
                     ▼
         ┌───────────────────────┐
         │  SMART RECOMMENDATIONS │
         │  • Outfit suggestions  │
         │  • Duplicate detection │
         │  • Trip packing plans  │
         │  • Donation candidates │
         └───────────────────────┘
```

| Component | Technology | Why |
|-----------|-----------|-----|
| Vision | ResNet50 | 2048-dim embeddings from penultimate layer |
| LLM | Gemini 2.0 Flash | Multimodal — analyzes images AND reasons about outfits |
| Vector DB | ChromaDB | Cosine similarity for finding visual duplicates |
| Weather | Open-Meteo | Real forecasts for trip planning (free, no key) |
| Backend | FastAPI | 10 REST endpoints, sub-100ms response time |
| Frontend | Streamlit | Premium glassmorphism UI |

---

## 📊 Key Features Demo

### 1. 📸 AI Auto-Classification

Upload a photo → AI identifies **type, color, pattern, fabric, style, season, occasion** in seconds.

### 2. 🧬 AI Personal Stylist

Upload a selfie → AI analyzes your **physical features** (skin tone, face shape) -> Recommends outfits that strictly compliment YOUR look.

### 2. 🛍️ Shopping Duplicate Detector

Before buying: snap a photo → cosine similarity compares against your **entire wardrobe** → warns you if you already own something similar → **saves money AND reduces waste**.

### 3. 👗 Personalized Outfit Generator

Input: occasion + weather + your style preferences
Output: AI-curated outfit from YOUR wardrobe with a styling explanation.

### 4. ✈️ Capsule Trip Packer

AI creates a **minimal packing list** with day-by-day outfit plans and **chain-of-thought reasoning** for every styling decision.

### 5. ♻️ Donation Detective

AI scans your wardrobe against your stated style preference and identifies items that no longer fit — encouraging donation to extend their lifecycle.

### 6. 📊 Sustainability Dashboard

Real-time tracking: CO₂ saved, wardrobe versatility score, AI-generated eco tips.

---

## 🌱 Impact Metrics

| Metric | Per User Per Year |
|--------|------------------|
| 🌿 CO₂ Prevented | **~328 kg** (40 items × 8.2 kg) |
| 💧 Water Saved | **~108,000 L** (40 items × 2,700 L) |
| 💰 Money Saved | **~$1,200** (from prevented redundant purchases) |
| ♻️ Items Donated | **~5–8** items given a second life |

> If **1 million users** adopt EcoStyle AI, we'd prevent **328,000 tons of CO₂** annually — equivalent to taking **71,000 cars off the road**.

---

## 🛣️ Roadmap

| Phase | Features | Timeline |
|-------|----------|----------|
| ✅ **Now** | AI wardrobe, shopping advisor, trip planner, donation detective | Complete |
| 🔜 **Next** | Virtual try-on, social sharing, mobile app | 3 months |
| 🔮 **Future** | Brand partnerships, carbon credit integration, marketplace | 6 months |

---

## 👥 Team

We are passionate about **sustainable technology** and believe AI should help people consume more responsibly.

---

## 🎯 The Ask

- **Try it:** Upload your wardrobe and see AI in action
- **Impact:** Every item you reuse saves 8.2 kg of CO₂
- **Vision:** A world where technology helps us buy less, wear more, waste nothing

> **"The most sustainable garment is the one already in your closet."**

---

<div style="text-align: center;">

### 🌿 EcoStyle AI — Wear What You Own. Save the Planet

**Built with 💚 using Gemini 2.0 + PyTorch + ChromaDB**

</div>
