# utils.py - Helper functions for EventCast

def clean_input(text):
    """
    Cleans user input:
    - removes extra spaces
    - converts to lowercase
    """
    return text.strip().lower()


def format_weather_output(city, temperature, windspeed, rain=None):
    """
    Formats weather data in a clean display format.
    """
    print("\n================ WEATHER REPORT ================")
    print(f"📍 City: {city}")
    print(f"🌡 Temperature: {temperature}°C")
    print(f"💨 Wind Speed: {windspeed} km/h")

    if rain is not None:
        print(f"🌧 Rain Chance: {rain}%")

    print("===============================================\n")


def format_result(event, score, decision, reasons):
    """
    Formats final event decision output.
    """
    print("\n================ EVENT ANALYSIS ================")
    print(f"🎯 Event: {event}")
    print(f"📊 Score: {score}/100")
    print(f"📌 Result: {decision}")

    print("\n🧠 Reasoning:")
    for reason in reasons:
        print(f"- {reason}")

    print("===============================================\n")


def validate_event(event):
    """
    Checks if event input is valid.
    Returns cleaned event or None if invalid.
    """
    valid_events = {
        "1": "football",
        "2": "cricket",
        "3": "concert",
        "4": "camping",
        "5": "cycling",
        "football": "football",
        "cricket": "cricket",
        "concert": "concert",
        "camping": "camping",
        "cycling": "cycling"
    }

    event = clean_input(event)

    return valid_events.get(event)


def get_rating(score):
    """
    Converts score into human-readable category.
    score = 100
    """
    if score >= 80:
        return "🟢 Excellent conditions"
    elif score >= 60:
        return "🟡 Acceptable conditions"
    elif score >= 40:
        return "🟠 Risky conditions"
    else:
        return "🔴 Not suitable"