"""
StudentTrip AI — AI-assisted Travel Planner for Students
=========================================================
Run:  streamlit run app.py

NOTE: This is a rule-based AI prototype. No paid API is required.
      See utils/planner.py and utils/recommender.py for the engine.
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime

from utils.planner import generate_itinerary, calculate_budget
from utils.recommender import get_recommendations

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="StudentTrip AI",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Global CSS
# ---------------------------------------------------------------------------

st.markdown("""
<style>
/* General */
html, body, [class*="css"] { font-family: 'Segoe UI', sans-serif; }

/* Metric cards */
.metric-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 1.2rem 1.5rem;
    border-radius: 12px;
    color: white;
    text-align: center;
    margin-bottom: 0.5rem;
}
.metric-card .val { font-size: 1.8rem; font-weight: 700; }
.metric-card .lbl { font-size: 0.8rem; opacity: 0.85; }

/* Day card */
.day-card {
    background: #f8f9ff;
    border-left: 4px solid #667eea;
    padding: 1rem 1.2rem;
    border-radius: 8px;
    margin-bottom: 0.8rem;
}
.day-title { font-size: 1.1rem; font-weight: 700; color: #3d3d6b; margin-bottom: 0.5rem; }

/* Hero */
.hero {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    padding: 3.5rem 2rem;
    border-radius: 16px;
    color: white;
    text-align: center;
    margin-bottom: 2rem;
}
.hero h1 { font-size: 3rem; margin: 0; }
.hero p  { font-size: 1.15rem; opacity: 0.85; margin-top: 0.5rem; }

/* Feature card */
.feat-card {
    background: white;
    border: 1px solid #e8e8f0;
    border-radius: 12px;
    padding: 1.4rem;
    height: 100%;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}
.feat-card h4 { color: #3d3d6b; margin-top: 0; }

/* Recommendation card */
.rec-card {
    background: white;
    border: 1px solid #e8e8f0;
    border-radius: 12px;
    padding: 1.2rem;
    margin-bottom: 0.8rem;
    box-shadow: 0 2px 6px rgba(0,0,0,0.05);
}

/* Tip box */
.tip-box {
    background: #fffbf0;
    border-left: 3px solid #f0a500;
    padding: 0.8rem 1rem;
    border-radius: 6px;
    font-size: 0.9rem;
    margin-top: 0.5rem;
}

/* Alert */
.success-banner {
    background: #d4edda; border: 1px solid #c3e6cb;
    border-radius: 8px; padding: 0.8rem 1.2rem; color: #155724;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Sidebar navigation
# ---------------------------------------------------------------------------

PAGES = ["🏠 Home", "✈️ Plan My Trip", "🗺️ Destination Finder"]

with st.sidebar:
    st.markdown("## 🎒 StudentTrip AI")
    st.caption("AI-assisted prototype · No API key needed")
    st.divider()
    page = st.radio("Navigate", PAGES, label_visibility="collapsed")
    st.divider()
    st.caption("💡 **Tip:** Prices are sample estimates for planning purposes only.")
    st.caption("🛠️ Built with Python + Streamlit")

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

MONTHS = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]
TRAVEL_STYLES = ["Budget", "Adventure", "Relaxation", "Cultural", "Nature", "Backpacking"]
ACTIVITIES    = ["Sightseeing", "Beaches", "Mountains", "Museums",
                 "Historical places", "Shopping", "Adventure", "Nightlife", "Food"]
ACCOM_OPTIONS = ["Hostel / Dorm", "Budget Hotel", "Guesthouse / Homestay",
                 "Mid-range Hotel", "Resort"]
FOOD_OPTIONS  = ["Any", "Vegetarian", "Vegan", "Non-Vegetarian", "Street Food Only"]


def fmt_inr(amount: int | float) -> str:
    """Format a number as Indian Rupees."""
    return f"₹{int(amount):,}"


def style_icon(style: str) -> str:
    icons = {"Budget": "💰", "Adventure": "🧗", "Relaxation": "🌴",
             "Cultural": "🏛️", "Nature": "🌿", "Backpacking": "🎒"}
    return icons.get(style, "✈️")


# ---------------------------------------------------------------------------
# PAGE 1 — HOME
# ---------------------------------------------------------------------------

if page == "🏠 Home":
    # Hero
    st.markdown("""
    <div class="hero">
        <h1>✈️ StudentTrip AI</h1>
        <p><em>"Plan More. Spend Less. Travel Smarter."</em></p>
        <p>Your AI-powered travel companion built for college & university students across India.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### What is StudentTrip AI?")
    st.markdown("""
    StudentTrip AI is an **AI-assisted prototype** that helps students plan affordable,
    memorable trips without blowing their budget. Enter your destination, budget, and
    preferences — and get a personalised day-by-day itinerary in seconds.

    > ⚠️ *This is a rule-based AI prototype. All prices shown are **sample estimates** for
    > planning purposes and not live data.*
    """)

    # Features
    st.markdown("### ✨ Features")
    c1, c2, c3 = st.columns(3)
    features = [
        ("🗓️", "Smart Itinerary", "Day-by-day plans with morning, afternoon & evening activities tailored to your travel style."),
        ("💸", "Budget Calculator", "Breaks your budget into transport, accommodation, food, and activities with a visual pie chart."),
        ("📍", "Destination Finder", "AI-scored recommendations from 20+ Indian destinations based on your preferences."),
        ("🎯", "Student-Focused", "Every recommendation is filtered for student-friendliness, safety score, and affordability."),
        ("📱", "Mobile-Friendly", "Clean, responsive design that works on any screen size."),
        ("🔌", "LLM-Ready", "Architecture designed to plug in OpenAI or any LLM for generative upgrades."),
    ]
    cols = [c1, c2, c3, c1, c2, c3]
    for col, (icon, title, desc) in zip(cols, features):
        with col:
            st.markdown(f"""
            <div class="feat-card">
                <h4>{icon} {title}</h4>
                <p style="color:#666;font-size:0.88rem">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    # How it works
    st.markdown("---")
    st.markdown("### 🔄 How It Works")
    h1, h2, h3, h4 = st.columns(4)
    steps = [
        ("1️⃣", "Fill the Form", "Enter your destination, budget, days, style, and activities."),
        ("2️⃣", "AI Scores It", "Our rule-based engine scores destinations and plans your trip."),
        ("3️⃣", "Get Your Plan", "Receive a full itinerary with daily activities and food tips."),
        ("4️⃣", "Pack & Go!", "Review the budget breakdown and head off on your adventure."),
    ]
    for col, (num, title, desc) in zip([h1, h2, h3, h4], steps):
        with col:
            st.markdown(f"**{num} {title}**")
            st.caption(desc)

    # Travel tips
    st.markdown("---")
    st.markdown("### 💡 Student Travel Tips")
    tips = [
        "🚆 **Book trains on IRCTC** 60–90 days in advance for the best fares (Tatkal is pricey!).",
        "🏨 **Hostels > Hotels** — Hostels in India start at ₹300/night and are great for meeting fellow travellers.",
        "🍽️ **Eat local** — A thali meal costs ₹80–150 and is far better than tourist restaurants.",
        "📅 **Avoid peak season** — October–December is popular. Try shoulder months for better deals.",
        "💳 **Keep emergency cash** — UPI works everywhere but carry some cash for remote spots.",
        "🎒 **Travel light** — A 30–40L bag is enough for a week. Avoid luggage fees.",
        "📱 **Offline maps** — Download Google Maps offline before you leave Wi-Fi.",
        "🤝 **Travel in groups** — Split accommodation and taxi costs to stretch every rupee.",
    ]
    t1, t2 = st.columns(2)
    for i, tip in enumerate(tips):
        (t1 if i % 2 == 0 else t2).markdown(tip)

    st.markdown("---")
    st.info("👉 Head to **✈️ Plan My Trip** in the sidebar to get started!")


# ---------------------------------------------------------------------------
# PAGE 2 — TRIP PLANNER
# ---------------------------------------------------------------------------

elif page == "✈️ Plan My Trip":
    st.title("✈️ AI Trip Planner")
    st.caption("🤖 AI-assisted prototype · estimates based on sample data")

    # ── Input form ──────────────────────────────────────────────────────────
    with st.form("trip_form"):
        st.subheader("📋 Tell Us About Your Trip")
        r1c1, r1c2 = st.columns(2)
        with r1c1:
            from_city    = st.text_input("🏙️ Starting City", placeholder="e.g. Pune")
            destination  = st.text_input("📍 Destination", placeholder="e.g. Goa")
            num_travelers = st.number_input("👥 Number of Students", min_value=1, max_value=20, value=4)
        with r1c2:
            days         = st.slider("📅 Number of Days", 1, 30, 5)
            total_budget = st.number_input("💰 Total Budget (₹ INR)", min_value=0, value=20000, step=500)
            month        = st.selectbox("🗓️ Travel Month", MONTHS,
                                        index=MONTHS.index(datetime.now().strftime("%B")))

        r2c1, r2c2 = st.columns(2)
        with r2c1:
            travel_style  = st.selectbox("🎒 Travel Style", TRAVEL_STYLES)
            accommodation = st.selectbox("🏨 Accommodation Preference", ACCOM_OPTIONS)
        with r2c2:
            food_pref  = st.selectbox("🍽️ Food Preference", FOOD_OPTIONS)
            activities = st.multiselect("🎯 Preferred Activities", ACTIVITIES,
                                        default=["Sightseeing", "Food"])

        submitted = st.form_submit_button("🚀 Generate My Itinerary", use_container_width=True)

    # ── Validation ──────────────────────────────────────────────────────────
    if submitted:
        errors = []
        if not from_city.strip():
            errors.append("⚠️ Starting city cannot be empty.")
        if not destination.strip():
            errors.append("⚠️ Destination cannot be empty.")
        if total_budget <= 0:
            errors.append("⚠️ Budget must be greater than zero.")
        if num_travelers < 1:
            errors.append("⚠️ Number of travelers must be at least 1.")
        if not (1 <= days <= 30):
            errors.append("⚠️ Number of days must be between 1 and 30.")
        if not activities:
            errors.append("⚠️ Please select at least one activity.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            # ── Generate plan ────────────────────────────────────────────
            with st.spinner("🤖 AI is planning your trip..."):
                itinerary = generate_itinerary(
                    destination=destination.strip(),
                    days=days,
                    travel_style=travel_style,
                    activities=activities,
                    total_budget=float(total_budget),
                    num_travelers=num_travelers,
                    food_pref=food_pref,
                )
                budget_breakdown = calculate_budget(
                    total_budget=float(total_budget),
                    num_travelers=num_travelers,
                    days=days,
                    travel_style=travel_style,
                )

            st.success(f"✅ Your {days}-day trip from **{from_city.strip()}** to **{destination.strip()}** is ready!")

            # ── Summary metrics ──────────────────────────────────────────
            st.markdown("---")
            st.subheader("📊 Trip Summary")
            mc1, mc2, mc3, mc4 = st.columns(4)
            mc1.markdown(f"""<div class="metric-card">
                <div class="val">{days}</div><div class="lbl">Days</div></div>""",
                unsafe_allow_html=True)
            mc2.markdown(f"""<div class="metric-card">
                <div class="val">{num_travelers}</div><div class="lbl">Students</div></div>""",
                unsafe_allow_html=True)
            mc3.markdown(f"""<div class="metric-card">
                <div class="val">{fmt_inr(budget_breakdown['cost_per_person'])}</div>
                <div class="lbl">Per Person</div></div>""",
                unsafe_allow_html=True)
            mc4.markdown(f"""<div class="metric-card">
                <div class="val">{fmt_inr(budget_breakdown['daily_cost_per_person'])}</div>
                <div class="lbl">Per Day/Person</div></div>""",
                unsafe_allow_html=True)

            # ── Tabs: Itinerary | Budget | Tips ─────────────────────────
            tab1, tab2, tab3 = st.tabs(["🗓️ Day-by-Day Itinerary", "💸 Budget Breakdown", "💡 Travel Tips"])

            # ── Tab 1: Itinerary ─────────────────────────────────────────
            with tab1:
                st.markdown(f"### 🗺️ {days}-Day Itinerary — {destination.strip()} "
                            f"({style_icon(travel_style)} {travel_style})")
                for day_data in itinerary:
                    d = day_data["day"]
                    with st.expander(f"📅 Day {d}  —  Est. {fmt_inr(day_data['daily_cost'])} / person",
                                     expanded=(d == 1)):
                        col_a, col_b = st.columns([2, 1])
                        with col_a:
                            st.markdown(f"**🌅 Morning**   — {day_data['morning']}")
                            st.markdown(f"**☀️ Afternoon** — {day_data['afternoon']}")
                            st.markdown(f"**🌙 Evening**   — {day_data['evening']}")
                        with col_b:
                            st.metric("🎯 Activities", fmt_inr(day_data["activity_cost"]))
                            st.metric("🍽️ Food",       fmt_inr(day_data["food_cost"]))
                            st.metric("🚗 Local Transport", fmt_inr(day_data["transport_cost"]))
                        st.markdown(f'<div class="tip-box">🍽️ <b>Food Tip:</b> {day_data["food_tip"]}</div>',
                                    unsafe_allow_html=True)
                        st.markdown(f'<div class="tip-box" style="background:#f0f8ff;border-color:#4a90d9">🚗 <b>Transport:</b> {day_data["transport_tip"]}</div>',
                                    unsafe_allow_html=True)

            # ── Tab 2: Budget ────────────────────────────────────────────
            with tab2:
                st.markdown("### 💸 Budget Breakdown")
                b = budget_breakdown

                bc1, bc2 = st.columns([1, 1])
                with bc1:
                    labels   = ["Transport", "Accommodation", "Food", "Activities", "Miscellaneous"]
                    values   = [b["transport"], b["accommodation"], b["food"], b["activities"], b["misc"]]
                    colours  = ["#667eea", "#764ba2", "#f093fb", "#f5576c", "#4facfe"]
                    fig_pie  = px.pie(
                        names=labels, values=values,
                        title=f"Budget Split — {fmt_inr(total_budget)} Total",
                        color_discrete_sequence=colours,
                        hole=0.4,
                    )
                    fig_pie.update_traces(textposition="inside", textinfo="percent+label")
                    fig_pie.update_layout(showlegend=False, margin=dict(t=40, b=10))
                    st.plotly_chart(fig_pie, use_container_width=True)

                with bc2:
                    st.markdown("#### Category-wise Estimates")
                    for lbl, val in zip(labels, values):
                        col_l, col_r = st.columns([2, 1])
                        col_l.markdown(f"**{lbl}**")
                        col_r.markdown(f"**{fmt_inr(val)}**")
                    st.divider()
                    st.markdown(f"**Total Estimated Cost** &nbsp;&nbsp; {fmt_inr(b['total_estimated'])}")
                    st.markdown(f"**Cost Per Student** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; {fmt_inr(b['cost_per_person'])}")
                    remaining = total_budget - b["total_estimated"]
                    color = "green" if remaining >= 0 else "red"
                    st.markdown(f"**Remaining Budget** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "
                                f"<span style='color:{color};font-weight:700'>{fmt_inr(remaining)}</span>",
                                unsafe_allow_html=True)

                # Bar chart per day
                if len(itinerary) > 1:
                    st.markdown("#### Daily Cost Per Person")
                    day_labels = [f"Day {d['day']}" for d in itinerary]
                    day_costs  = [d["daily_cost"] for d in itinerary]
                    fig_bar = px.bar(
                        x=day_labels, y=day_costs,
                        labels={"x": "Day", "y": "Cost (₹)"},
                        color=day_costs,
                        color_continuous_scale="Purples",
                        title="Estimated Daily Spend Per Person",
                    )
                    fig_bar.update_layout(coloraxis_showscale=False, margin=dict(t=40, b=10))
                    st.plotly_chart(fig_bar, use_container_width=True)

            # ── Tab 3: Tips ──────────────────────────────────────────────
            with tab3:
                st.markdown("### 💡 Smart Tips for Your Trip")
                st.markdown(f"""
**🏨 Accommodation ({accommodation})**
- Book at least 2–3 weeks in advance, especially for {month}.
- Check Hostelworld, Zostel, or OYO for budget stays.
- Shared dorms can go as low as ₹300–500/night.

**🚆 Getting There from {from_city.strip()}**
- Check train options on [IRCTC](https://www.irctc.co.in). Sleeper class is cheapest.
- For buses, check RedBus or state transport websites.
- Compare flight fares on Google Flights, MakeMyTrip, or Ixigo if the distance is large.

**🎒 Packing Essentials**
- Light backpack (30–40 L), universal adapter, reusable water bottle
- Offline maps downloaded, UPI set up, a small emergency cash envelope

**📅 Best Time to Visit {destination.strip()}**
- Our data suggests {month} can be a good time — verify locally for weather updates.

**⚠️ Safety Reminders**
- Always share your itinerary with a friend or family member.
- Keep digital copies of your ID, tickets, and bookings.
- Stay aware of local emergency numbers.
""")


# ---------------------------------------------------------------------------
# PAGE 3 — DESTINATION FINDER
# ---------------------------------------------------------------------------

elif page == "🗺️ Destination Finder":
    st.title("🗺️ Destination Finder")
    st.caption("AI-scored recommendations from 20+ Indian student-friendly destinations")

    # ── Filters ─────────────────────────────────────────────────────────────
    with st.form("rec_form"):
        st.subheader("🔍 Your Preferences")
        rc1, rc2, rc3 = st.columns(3)
        with rc1:
            r_budget = st.number_input("💰 Total Budget (₹)", min_value=1000, value=15000, step=500)
            r_days   = st.slider("📅 Days Available", 1, 15, 4)
        with rc2:
            r_style  = st.selectbox("🎒 Travel Style", TRAVEL_STYLES)
            r_month  = st.selectbox("🗓️ Travel Month", MONTHS,
                                    index=MONTHS.index(datetime.now().strftime("%B")))
        with rc3:
            r_travelers  = st.number_input("👥 No. of Students", min_value=1, max_value=20, value=3)
            r_activities = st.multiselect("🎯 Activities", ACTIVITIES, default=["Sightseeing"])
        find_btn = st.form_submit_button("🔍 Find Destinations", use_container_width=True)

    if find_btn:
        if r_budget <= 0:
            st.error("⚠️ Budget must be greater than zero.")
        else:
            with st.spinner("🔎 Scoring destinations..."):
                recs = get_recommendations(
                    budget=float(r_budget),
                    days=r_days,
                    travel_style=r_style,
                    activities=r_activities,
                    month=r_month,
                    num_travelers=r_travelers,
                    top_n=8,
                )

            if recs.empty:
                st.warning("No destination data found. Please check data/destinations.csv.")
            else:
                st.success(f"✅ Found **{len(recs)}** destinations matching your preferences!")
                st.markdown("---")

                # ── Score chart ──────────────────────────────────────────
                fig_score = px.bar(
                    recs,
                    x="destination", y="match_score",
                    color="match_score",
                    color_continuous_scale="Purples",
                    title="AI Match Score by Destination (higher = better fit)",
                    labels={"destination": "Destination", "match_score": "Match Score"},
                )
                fig_score.update_layout(coloraxis_showscale=False, xaxis_tickangle=-30, margin=dict(t=40))
                st.plotly_chart(fig_score, use_container_width=True)

                # ── Cards ────────────────────────────────────────────────
                st.markdown("### 📍 Recommended Destinations")
                for i, row in recs.iterrows():
                    rank_emoji = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣"][i]
                    affordable = row["estimated_total_cost"] <= r_budget
                    badge = "✅ Within Budget" if affordable else "⚠️ May Exceed Budget"
                    badge_color = "green" if affordable else "orange"

                    with st.expander(
                        f"{rank_emoji}  **{row['destination']}**, {row['state']}  —  "
                        f"Score: {row['match_score']:.0f}  |  {fmt_inr(row['cost_per_person'])} / person",
                        expanded=(i < 3),
                    ):
                        dc1, dc2, dc3 = st.columns(3)
                        dc1.metric("💰 Daily Cost", fmt_inr(row["average_daily_cost"]))
                        dc2.metric("👥 Group Total", fmt_inr(row["estimated_total_cost"]))
                        dc3.metric("🛡️ Safety Score", f"{row['safety_score']}/10")

                        st.markdown(
                            f"**Travel Types:** {row['travel_type']}  \n"
                            f"**Activities:** {row['activities']}  \n"
                            f"**Ideal Duration:** {int(row['ideal_days'])} days  \n"
                            f"**Budget Status:** <span style='color:{badge_color};font-weight:600'>{badge}</span>",
                            unsafe_allow_html=True,
                        )

                # ── Scatter chart ────────────────────────────────────────
                st.markdown("---")
                st.markdown("### 📊 Cost vs. Match Score")
                fig_scatter = px.scatter(
                    recs,
                    x="cost_per_person", y="match_score",
                    size="popularity_score", color="destination",
                    hover_name="destination",
                    labels={"cost_per_person": "Cost per Person (₹)", "match_score": "Match Score"},
                    title="Cost per Person vs. AI Match Score (bubble size = popularity)",
                )
                fig_scatter.update_layout(margin=dict(t=40))
                st.plotly_chart(fig_scatter, use_container_width=True)

                # ── Table ────────────────────────────────────────────────
                with st.expander("📋 View Full Comparison Table"):
                    display_df = recs.copy()
                    display_df["cost_per_person"] = display_df["cost_per_person"].apply(fmt_inr)
                    display_df["estimated_total_cost"] = display_df["estimated_total_cost"].apply(fmt_inr)
                    display_df.columns = [
                        "Destination", "State", "Travel Type", "Activities",
                        "Daily Cost", "Group Total", "Per Person",
                        "Safety", "Popularity", "Match Score", "Ideal Days"
                    ]
                    st.dataframe(display_df, use_container_width=True, hide_index=True)
