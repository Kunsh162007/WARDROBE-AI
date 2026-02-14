# 🌿 EcoStyle AI — Winning Pitch Deck Structure

> **Note to Presenter:** I have created a `demo_app.py` in the `frontend/` folder. Run it with `streamlit run frontend/demo_app.py` to see the "Demo Mode" UI. Take screenshots of that app to fill the image placeholders below!

---

## 🎨 Slide 1: Title Slide

**Headline:** EcoStyle AI
**Sub-headline:** The Sustainable Stylist in Your Pocket.
**Visual:** ![Hero Image](screenshots/dashboard.png)
*(Screenshot of the Dashboard Home from demo_app.py)*

**Presenter Notes:** "Good morning. We are Team [Name], and we're here to solve fashion's biggest problem with its smartest solution."

---

## 🌍 Slide 2: The Problem (The "Why")

**Headline:** The Fashion Industry is Broken.
**Bullet Points:**

* **92 Million Tons** of textile waste annually.
* **20% Utilization:** We only wear 20% of what we own.
* **The Paradox:** "I have nothing to wear" + Overflowing Closets.
**Visual:** [Use a stock image of a landfill of clothes vs. a confused shopper]
**Key Stat:** "Doubling the life of clothing reduces emissions by 44%."

---

## 💡 Slide 3: Our Solution

**Headline:** Shop Your Own Closet First.
**Sub-headline:** EcoStyle AI digitizes your wardrobe to unlock its hidden potential.
**Visual:** ![Wardrobe Gallery](screenshots/wardrobe.png)
*(Screenshot of the 'My Wardrobe' Grid from demo_app.py)*

**Core Features:**

1. **Digitize:** One-click upload with GenAI auto-tagging.
2. **Organize:** A searchable, visual inventory of everything you own.
3. **Optimize:** AI suggests outfits you never thought of.

---

## 🧠 Slide 4: The Technology (Visual + LLM)

**Headline:** Multimodal GenAI Architecture.
**Diagram:**
`User Photo` → `ResNet50 (Vision Embeddings)` → `Vector DB (Chroma)`
`Text Context` → `Gemini 2.0 Flash` → `Personalized Styling`

**Unfair Advantage:**

* **Visual-First Search:** We don't just match keywords; we find items that *look* similar using 2048-dimensional vector embeddings.
* **Zero-Shot Learning:** Works instantly for any user without training.

---

## 🛍️ Slide 5: The "Killer Feature" — Shopping Advisor

**Headline:** Stop Buying Duplicates.
**Scenario:** You're in a store. You see a black shirt. Do you buy it?
**Visual:** ![Shopping Advisor Alert](screenshots/shopping_advisor.png)
*(Screenshot of 'Shopping Advisor' showing a Duplicate Alert from demo_app.py)*

**The Magic:** EcoStyle AI scans your *home* wardrobe instantly.

* "You already own a 92% match!"
* **Impact:** Saves money (~$400/yr) and saves the planet.

---

## 👗 Slide 6: AI Stylist & Trip Planner

**Headline:** Look Good, Do Good.
**Visual:** ![Trip Planner](screenshots/trip_planner.png)
*(Screenshot of the Packing List from demo_app.py)*

**Use Cases:**

* **Date Night:** "Create a chic outfit for 15°C weather."
* **Travel:** "Pack a capsule wardrobe for 5 days in Paris." -> AI generates a packing list based on *real weather data*.

---

## 📊 Slide 7: Business Model & Impact

**Headline:** Sustainability as a Service (SaaS).
**Revenue Streams:**

1. **Freemium B2C:** Basic closet is free. Premium AI styling for $4.99/mo.
2. **B2B Retail API:** "Check Your Closet" button for e-commerce sites (prevents returns).

**Impact Metrics:**

* **CO2 Saved:** ~8.2kg per reused item.
* **Water Saved:** ~2,700L per cotton item avoided.

---

## 🚀 Slide 8: Roadmap & Vision

**Headline:** The Future of Circular Fashion.

* **Now:** AI Wardrobe & Shopping Advisor.
* **Next (3 Months):** Social Closet Sharing (borrow from friends).
* **Future (12 Months):** Automated Resale Marketplace Integration.

---

## 🏆 Slide 9: Conclusion

**Headline:** EcoStyle AI.
**Call to Action:** "The most sustainable garment is the one you already own. Let's help the world wear it."
**Contact:** [GitHub Link] | [Demo Link]

---

### **Appendix: Technical Details for Judges**

* **Frontend:** Streamlit with Custom CSS (Glassmorphism).
* **Backend:** FastAPI (Python).
* **AI:** Google Gemini 2.0 Flash + PyTorch ResNet50.
* **Database:** ChromaDB (Vector Store).
* **Deployment:** Docker + Render.
