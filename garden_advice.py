# Get season and plant type from user input
season = input("Enter the current season (summer/winter): ").strip().lower()
plant_type = input("Enter the plant type (flower/vegetable): ").strip().lower()

# Variable to hold gardening advice
advice = ""

# Determine advice based on the season
if season == "summer":
    advice += "Water your plants regularly and provide some shade.\n"
elif season == "winter":
    advice += "Protect your plants from frost with covers.\n"
else:
    advice += "No advice for this season.\n"

# Determine advice based on the plant type
if plant_type == "flower":
    advice += "Use fertiliser to encourage blooms."
elif plant_type == "vegetable":
    advice += "Keep an eye out for pests!"
else:
    advice += "No advice for this type of plant."

# Print the generated advice
print(advice)


def recommend_plants(season):
    """Return a list of plants suitable for the given season."""
    recommendations = {
        "summer": ["tomatoes", "sunflowers", "basil"],
        "winter": ["kale", "garlic", "pansies"],
    }
    return recommendations.get(season, ["No recommendations available for this season."])


# Print plant recommendations for the current season
recommended = recommend_plants(season)
print("Recommended plants for this season:", ", ".join(recommended))