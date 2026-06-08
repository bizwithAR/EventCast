🌦 EventCast — Weather-Based Event Suitability Analyzer
📌 Overview

EventCast is a Python application that fetches real-time weather data and determines whether conditions are suitable for specific events such as football matches, concerts, camping, cycling, and more.

It combines:

Live weather API data
Event-specific rule engine
Risk scoring system
Clean CLI interface
🚀 Features
🌍 City-based weather lookup using Open-Meteo API
📡 Real-time weather data (temperature, wind speed, rain probability)
🎯 Event-based decision system (sports, concerts, outdoor activities)
⚖️ Smart scoring system (0–100 event suitability score)
🧠 Reason-based output (explains why an event is suitable or not)
❌ Error handling for invalid cities and API failures
📦 Modular multi-file Python structure
🧠 How It Works
User enters a city and event type
Program fetches coordinates via geocoding API
Weather data is retrieved using Open-Meteo forecast API
Decision engine evaluates conditions
System outputs:
Weather summary
Suitability score
Final recommendation
Reasoning
📂 Project Structure
EventCast/
│
├── main.py              Entry point (user interaction + flow control)
├── weatherapi.py        API handling (geocoding + weather fetch)
├── decision.py          Event rule engine + scoring logic
├── utils.py             Helper functions (formatting, validation)
├── README.md            Project documentation
🎯 Supported Events
⚽ Football / Cricket
🎤 Concerts
🥾 Camping / Hiking
🚴 Cycling
🏃 Running / Marathon
📊 Decision System

Event suitability is calculated using:

Temperature range checks
Wind speed thresholds
Rain probability analysis
Event-specific risk weighting

Output categories:

🟢 80–100 → Excellent conditions
🟡 60–79 → Acceptable
🟠 40–59 → Risky
🔴 0–39 → Not suitable
🛠 Technologies Used
Python 3
Requests library
Open-Meteo API
Modular programming design
📦 Installation & Usage
git clone https://github.com/yourusername/eventcast.git
cd eventcast
python main.py
💡 Example Output
📍 Dubai
📅 Event: Football Match

🌡 Temperature: 32°C
💨 Wind: 12 km/h
🌧 Rain Chance: 5%

Score: 85/100
🟢 Suitable for Football Match

Reason:
- Low rain probability
- Comfortable temperature range
- Safe wind conditions
🧠 What I Learned
Working with APIs in Python
Handling JSON data
Modular program design
Rule-based decision systems
Error handling and validation
Building real-world CLI applications
🚀 Future Improvements
Add 5-day forecast analysis
GUI or web version (Flask)
Save user history
Compare multiple cities
ML-based prediction upgrade