# Simple AI Travel Planner
# No external libraries required

# -----------------------------
# KNOWLEDGE BASE
# -----------------------------

places = [
    {
        "name": "Goa Beach",
        "type": "Beach",
        "cost": 5000,
        "rating": 4.5,
        "food": "Seafood"
    },
    {
        "name": "Jaipur Palace",
        "type": "Heritage",
        "cost": 7000,
        "rating": 4.7,
        "food": "Rajasthani"
    },
    {
        "name": "Kerala Backwaters",
        "type": "Nature",
        "cost": 9000,
        "rating": 4.6,
        "food": "South Indian"
    },
    {
        "name": "Napa Valley",
        "type": "Wine",
        "cost": 12000,
        "rating": 4.8,
        "food": "Wine & Cheese"
    }
]

# -----------------------------
# USER INPUT
# -----------------------------

print("===== AI TRAVEL PLANNER =====")

budget = int(input("Enter Your Budget: "))
interest = input("Enter Interest (Beach/Heritage/Nature/Wine): ")
days = int(input("Enter Number of Days: "))

# -----------------------------
# RECOMMENDATION ENGINE
# -----------------------------

recommended_places = []

for place in places:

    if place["cost"] <= budget and \
       place["type"].lower() == interest.lower():

        recommended_places.append(place)

# -----------------------------
# DISPLAY RESULTS
# -----------------------------

print("\n===== RECOMMENDED DESTINATIONS =====")

if len(recommended_places) == 0:
    print("No places found within your budget.")

else:

    for place in recommended_places:

        print("\nPlace Name :", place["name"])
        print("Category   :", place["type"])
        print("Rating     :", place["rating"])
        print("Food       :", place["food"])
        print("Trip Cost  :", place["cost"])

# -----------------------------
# COST ESTIMATION
# -----------------------------

hotel_per_day = 3000
food_per_day = 1000
transport_per_day = 1500

total_cost = (hotel_per_day +
              food_per_day +
              transport_per_day) * days

print("\n===== ESTIMATED TOTAL COST =====")
print("Estimated Cost :", total_cost)

# -----------------------------
# SIMPLE ITINERARY
# -----------------------------

print("\n===== PERSONALIZED ITINERARY =====")

for day in range(1, days + 1):

    if day <= len(recommended_places):
        print("Day", day, ": Visit", recommended_places[day - 1]["name"])

    else:
        print("Day", day, ": Free Exploration")

print("\nThank You For Using AI Travel Planner!")
