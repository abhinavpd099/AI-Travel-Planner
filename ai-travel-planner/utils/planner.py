"""
Travel Itinerary & Budget Planner — rule-based (AI-assisted prototype).
Structured so an LLM API can later replace `generate_itinerary()` entirely.
"""

import random
from datetime import datetime

# ---------------------------------------------------------------------------
# Activity templates per travel style and activity type
# ---------------------------------------------------------------------------

_MORNING = {
    "Adventure":    ["River rafting session", "Trekking to a scenic viewpoint", "Rock climbing at local site",
                     "Early morning bungee jumping", "Paragliding over the valley"],
    "Cultural":     ["Visit the main historical monument", "Explore the old city bazaar",
                     "Tour a local museum", "Walk through heritage lanes", "Visit a famous temple or fort"],
    "Beach":        ["Sunrise beach walk", "Snorkelling in clear waters", "Kayaking along the coast",
                     "Beach yoga session", "Dolphin spotting boat ride"],
    "Nature":       ["Sunrise hike to a hilltop", "Bird-watching nature trail", "Waterfall trek",
                     "Visit a botanical garden", "Forest walk with a local guide"],
    "Relaxation":   ["Leisurely hotel breakfast with views", "Morning meditation at a quiet spot",
                     "Stroll through a local garden", "Visit a serene lake or dam",
                     "Explore a local flower market"],
    "Backpacking":  ["Early checkout and hostel check-in", "Explore the local market on foot",
                     "Visit a budget tourist attraction", "Talk to locals for hidden gem tips",
                     "Walk the main drag and note highlights"],
}

_AFTERNOON = {
    "Adventure":    ["ATV off-road ride", "Zip-lining through forest canopy", "Camping site setup",
                     "Mountain biking on trails", "Canyoning or waterfall rappelling"],
    "Cultural":     ["Lunch at a traditional dhaba or local eatery", "Craft & souvenir shopping",
                     "Attend a cultural workshop (pottery, weaving)", "Walk through a famous bazaar",
                     "Visit a palace or heritage museum"],
    "Beach":        ["Parasailing over the sea", "Explore beach shacks for lunch",
                     "Water park visit", "Beach volleyball with fellow travellers",
                     "Scuba diving intro session"],
    "Nature":       ["Visit a wildlife sanctuary", "Guided boat safari on a river",
                     "Explore a spice/tea plantation", "Photography at a scenic valley",
                     "Visit a local eco-resort for lunch"],
    "Relaxation":   ["Spa and Ayurvedic massage", "Lazy afternoon at a café with views",
                     "Visit a peaceful ashram or retreat", "Cooking class with local chef",
                     "Boat ride on a calm lake"],
    "Backpacking":  ["Street food lunch and hostel common room chill", "Visit a free or low-cost attraction",
                     "City bus or local auto ride tour", "Explore a local college area",
                     "Check out budget cafés and co-working spaces"],
}

_EVENING = {
    "Adventure":    ["Campfire dinner with group", "Night trek under the stars",
                     "Bonfire at campsite", "Local pub with fellow trekkers",
                     "Stargazing session"],
    "Cultural":     ["Watch a folk dance or cultural show", "Evening aarti at the ghats or temple",
                     "Rooftop dinner with city views", "Street food crawl",
                     "Visit a night bazaar"],
    "Beach":        ["Beach bonfire and BBQ", "Sunset cruise", "Shack dinner with live music",
                     "Night beach walk", "Attend a beach party"],
    "Nature":       ["Sunset at a viewpoint", "Campfire with nature sounds",
                     "Firefly trail walk (seasonal)", "Outdoor dinner near a stream",
                     "Evening birding walk"],
    "Relaxation":   ["Sunset rooftop dinner", "Evening stroll along promenade",
                     "Dessert café visit", "Rooftop stargazing with chai",
                     "Relaxing in a hammock at a resort"],
    "Backpacking":  ["Street food dinner under ₹150", "Hostel common room socialising",
                     "Cheap local bars", "Night walk through the city",
                     "Attend a free local event"],
}

_FOOD_TIPS = {
    "Goa":          ["Try fish curry rice at a beach shack", "Bebinca dessert is a must", "Visit Calangute for cheap seafood"],
    "Manali":       ["Hot Maggi at Rohtang is iconic", "Try Siddu (local bread) at Old Manali", "Budget cafés in Old Manali offer great food"],
    "Jaipur":       ["Pyaaz Kachori for breakfast", "Laal Maas (spicy mutton curry)", "Lassi at a local shop"],
    "Rishikesh":    ["Chotiwala restaurant is iconic", "Beatles Café for global cuisine", "Many budget cafés on the Lakshman Jhula side"],
    "Delhi":        ["Paranthe Wali Gali in Old Delhi", "Street food at Chandni Chowk", "Budget dhabas near university areas"],
    "Mumbai":       ["Vada Pav from street vendors", "Pav Bhaji at Juhu beach", "South Indian Udupi restaurants for cheap meals"],
    "Udaipur":      ["Thali meals at rooftop restaurants", "Pyaaz Kachori for breakfast", "Try Rajasthani Kadhi"],
    "Varanasi":     ["Kachori Sabzi at Kashi Chaat Bhandar", "Malaiyo in winter", "Lassi at Blue Lassi shop"],
    "Pondicherry":  ["French bakery breakfast on Rue de la Paix", "Seafood near the fishing harbour", "South Indian thali for lunch"],
    "Bengaluru":    ["MTR for traditional South Indian breakfast", "Masala Dosa is under ₹80 in local joints", "Street-side Puliyogare (tamarind rice)"],
    "Darjeeling":   ["Darjeeling tea tasting at a local garden café", "Momos in the bazaar", "Thukpa (noodle soup) for warmth"],
    "Shimla":       ["Chhole Bhature at Ridge Road", "Hot chocolate at a Mall Road café", "BBQ corn on The Mall"],
    "Mussoorie":    ["Try Aloo Ke Gutke (local potato dish)", "Momos near Kulri bazaar", "Hot chai and pakoras at lakkar bazaar"],
    "Amritsar":     ["Langar at Golden Temple (free community meal)", "Amritsari Kulcha at Kesar Da Dhaba", "Lassi at Gurdas Ram"],
    "Agra":         ["Petha sweet is unique to Agra", "Budget dhabas near Taj Mahal", "Street-side Chaat near Kinari Bazaar"],
    "Kochi":        ["Appam with Stew at a local joint", "Karimeen (fish) pollichathu", "Tea and banana chips from Fort Kochi stalls"],
    "Munnar":       ["Fresh tea at a plantation café", "Idiyappam with vegetable curry", "Banana leaf meal at a local restaurant"],
    "Hyderabad":    ["Biryani at Bawarchi or budget spots near old city", "Irani chai at Nimrah café", "Haleem in the evening"],
    "Kolkata":      ["Puchka (pani puri) on College Street", "Rolls from Nizam's", "Mishti Doi and Rasgulla for dessert"],
    "Ooty":         ["Nilgiri tea with fresh cream biscuits", "Varkey (local snack) at bakeries", "Ooty homemade chocolate from local shops"],
    "Leh-Ladakh":   ["Thukpa (noodle soup) everywhere", "Skyu (local pasta dish)", "Butter tea for acclimatisation"],
    "Hampi":        ["Rice and sambar meals for ₹80", "Fresh coconut water along Virupaksha temple road", "Budget café near Sule Bazaar"],
    "Coorg":        ["Pandi curry (pork) is famous here", "Kadambuttu (steamed rice dumplings)", "Freshly brewed Coorg black coffee"],
}

_TRANSPORT_TIPS = {
    "Adventure":   "Shared jeeps or local autos are cheapest. Rent a bike for flexibility (~₹400/day).",
    "Cultural":    "Use local city buses or metro. E-rickshaws are cheap for short distances.",
    "Beach":       "Rent a scooter (~₹300/day) for beach hopping. Local autos for short rides.",
    "Nature":      "Shared cabs from town to trailhead. Local buses to most national parks.",
    "Relaxation":  "Autos and local taxis. Book in advance for hill stations. Avoid peak-hour surge.",
    "Backpacking": "State buses and local share-autos are the cheapest. Walk whenever under 2 km.",
}

# ---------------------------------------------------------------------------
# Budget calculation
# ---------------------------------------------------------------------------

_COST_SPLITS = {
    "Budget":      {"transport": 0.20, "accommodation": 0.30, "food": 0.30, "activities": 0.12, "misc": 0.08},
    "Adventure":   {"transport": 0.20, "accommodation": 0.25, "food": 0.20, "activities": 0.28, "misc": 0.07},
    "Relaxation":  {"transport": 0.15, "accommodation": 0.40, "food": 0.25, "activities": 0.12, "misc": 0.08},
    "Cultural":    {"transport": 0.18, "accommodation": 0.30, "food": 0.25, "activities": 0.20, "misc": 0.07},
    "Nature":      {"transport": 0.22, "accommodation": 0.28, "food": 0.22, "activities": 0.20, "misc": 0.08},
    "Backpacking": {"transport": 0.25, "accommodation": 0.25, "food": 0.30, "activities": 0.12, "misc": 0.08},
}


def calculate_budget(total_budget: float, num_travelers: int, days: int,
                     travel_style: str) -> dict:
    """
    Split the total budget into cost categories.

    Returns a dict with per-category totals and per-person daily cost.
    """
    splits = _COST_SPLITS.get(travel_style, _COST_SPLITS["Budget"])
    breakdown = {k: round(total_budget * v) for k, v in splits.items()}
    breakdown["total_estimated"] = sum(breakdown.values())
    breakdown["cost_per_person"] = round(total_budget / max(num_travelers, 1))
    breakdown["remaining"] = round(total_budget - breakdown["total_estimated"])
    breakdown["daily_cost_per_person"] = round(
        breakdown["total_estimated"] / max(num_travelers, 1) / max(days, 1)
    )
    return breakdown


# ---------------------------------------------------------------------------
# Itinerary generation
# ---------------------------------------------------------------------------

def _pick(pool: list[str], used: set, seed_fallback: str) -> str:
    """Pick a unique item from pool, avoiding already-used ones."""
    available = [x for x in pool if x not in used]
    if not available:
        available = pool  # reset if all used
    choice = random.choice(available)
    used.add(choice)
    return choice


def generate_itinerary(destination: str, days: int, travel_style: str,
                        activities: list[str], total_budget: float,
                        num_travelers: int, food_pref: str = "Any") -> list[dict]:
    """
    Generate a day-by-day itinerary list.
    Each element is a dict with keys:
        day, morning, afternoon, evening, daily_cost, food_tip, transport_tip

    NOTE: This is a rule-based prototype. Replace this function with an
    LLM API call (e.g. OpenAI ChatCompletion) for generative itineraries.
    """
    random.seed(destination + str(days))  # reproducible per destination+days

    style = travel_style if travel_style in _MORNING else "Backpacking"
    daily_budget = round(total_budget / max(days * num_travelers, 1))

    food_tips = _FOOD_TIPS.get(destination, [
        "Try local street food for the best experience",
        "Ask your hostel for cheap local eatery recommendations",
        "Look for a local thali plate — filling and affordable",
    ])
    transport_tip = _TRANSPORT_TIPS.get(style, _TRANSPORT_TIPS["Backpacking"])

    used_m, used_a, used_e = set(), set(), set()

    itinerary = []
    for day in range(1, days + 1):
        morning   = _pick(_MORNING[style], used_m, style)
        afternoon = _pick(_AFTERNOON[style], used_a, style)
        evening   = _pick(_EVENING[style], used_e, style)
        food_tip  = food_tips[(day - 1) % len(food_tips)]

        # Approximate daily cost (activities + food + local transport)
        act_cost  = round(daily_budget * 0.35)
        food_cost = round(daily_budget * 0.30)
        local_t   = round(daily_budget * 0.15)
        daily_est = act_cost + food_cost + local_t

        itinerary.append({
            "day":            day,
            "morning":        morning,
            "afternoon":      afternoon,
            "evening":        evening,
            "activity_cost":  act_cost,
            "food_cost":      food_cost,
            "transport_cost": local_t,
            "daily_cost":     daily_est,
            "food_tip":       food_tip,
            "transport_tip":  transport_tip,
        })

    return itinerary
