# ✈️ StudentTrip AI — AI Travel Planner for Students

> *"Plan More. Spend Less. Travel Smarter."*

An **AI-assisted travel planning web app** built for college and university students in India.
Plan affordable, memorable trips based on your budget, travel style, and preferences — all without a paid API key.

> ⚠️ **Disclaimer:** This is a rule-based AI prototype. All prices shown are **sample estimates** for planning purposes only and do not reflect live data.

---

## 📸 Screenshots

> *(Add screenshots here after running the app)*

---

## ✨ Features

- 🗓️ **Day-by-Day Itinerary** — Morning, afternoon, and evening activities tailored to your travel style
- 💸 **Budget Calculator** — Smart budget split with interactive Plotly pie and bar charts
- 📍 **Destination Finder** — AI-scored recommendations from 20+ Indian destinations
- 🎯 **Student-Focused** — Every recommendation filtered for affordability, safety, and student-friendliness
- 📱 **Responsive UI** — Works cleanly on desktop and mobile
- 🔌 **LLM-Ready Architecture** — Drop in OpenAI or any LLM to upgrade from rule-based to generative AI

---

## 🛠️ Technology Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core language |
| Streamlit | Web UI framework |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Plotly | Interactive charts |
| Scikit-learn | (Ready for ML extensions) |

---

## 📁 Project Structure

```
ai-travel-planner/
├── app.py                    # Main Streamlit application (3 pages)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── .gitignore
│
├── data/
│   └── destinations.csv      # 23 Indian destinations with cost & tag data
│
├── utils/
│   ├── __init__.py           # Package exports
│   ├── planner.py            # Itinerary generation + budget calculator
│   └── recommender.py        # Rule-based destination scoring engine
│
└── assets/
    └── logo.png              # App logo (replace with your own)
```

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/ai-travel-planner.git
cd ai-travel-planner

# 2. Create and activate a virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## ▶️ How to Run

```bash
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

---

## 🧭 Example Usage

1. Navigate to **✈️ Plan My Trip** in the sidebar.
2. Enter:
   - Starting City: `Pune`
   - Destination: `Goa`
   - Students: `4`
   - Days: `5`
   - Budget: `₹25,000`
   - Month: `December`
   - Style: `Backpacking`
   - Activities: `Beaches`, `Food`, `Nightlife`
3. Click **🚀 Generate My Itinerary**.
4. View your day-by-day plan, budget pie chart, and travel tips.

Or navigate to **🗺️ Destination Finder** to discover new destinations scored by your preferences.

---

## 📊 Dataset Description

**File:** `data/destinations.csv`

| Column | Description |
|--------|-------------|
| `destination` | City/place name |
| `state` | Indian state |
| `average_daily_cost` | Estimated cost per person per day (₹) |
| `ideal_days` | Recommended trip duration |
| `travel_type` | Suitable travel styles (comma-separated) |
| `activities` | Available activities (comma-separated) |
| `best_months` | Best months to visit (comma-separated) |
| `student_friendly` | Boolean — is it budget-friendly for students? |
| `safety_score` | Safety rating out of 10 |
| `popularity_score` | Popularity rating out of 10 |

Currently includes **23 destinations**: Goa, Manali, Jaipur, Rishikesh, Delhi, Mumbai, Udaipur, Varanasi, Pondicherry, Bengaluru, Darjeeling, Shimla, Mussoorie, Amritsar, Agra, Kochi, Munnar, Hyderabad, Kolkata, Ooty, Leh-Ladakh, Hampi, Coorg.

---

## 🔮 Future Improvements

- [ ] Integrate OpenAI / Gemini API for generative itineraries
- [ ] Add weather API integration for real-time travel advisories
- [ ] Add train/bus fare lookup via IRCTC or RedBus APIs
- [ ] Hostel & hotel booking links (Zostel, OYO)
- [ ] User accounts and saved trips
- [ ] Export itinerary as PDF
- [ ] Multi-language support (Hindi, Tamil, etc.)
- [ ] Add more destinations (international, North-East India)
- [ ] Collaborative group trip planning

---

## 👤 Author

Built as an academic/portfolio project.
Feel free to fork, extend, and deploy!

---

## 📜 License

MIT License — free to use and modify.
