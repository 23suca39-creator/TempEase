import streamlit as st
from gtts import gTTS
import requests

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="TempEase",
    page_icon="🌡️",
    layout="centered"
)

# ---------------------------------------------------
# API KEY
# ---------------------------------------------------

API_KEY = "99bd038f337331392de38468e57b88d5"

# ---------------------------------------------------
# LANGUAGE TRANSLATIONS
# ---------------------------------------------------

translations = {

    "English": {
        "title": "Heatwave Protection System for India",
        "banner": "⚠️ Real-time Heatwave Safety Platform for Indian Families",
        "city": "Enter Your City",
        "button": "Check Heat Risk",
        "weather": "Current Weather",
        "temperature": "Temperature",
        "feels": "Feels Like",
        "humidity": "Humidity",
        "condition": "Condition",
        "risk_meter": "Heat Risk Meter",
        "risk_level": "Heat Risk Level",
        "alert": "Safety Alert",
        "tips": "Heat Safety Tips",
        "emergency": "Emergency Help",
        "voice": "Voice Alert",
        "warning_city": "Please enter your city.",
        "invalid_city": "City not found. Please enter a valid city.",
        "footer": "Built for Climate Safety & Public Awareness in India 🇮🇳"
    },

    "Tamil": {
        "title": "இந்தியாவிற்கான வெப்ப அலை பாதுகாப்பு அமைப்பு",
        "banner": "⚠️ இந்திய குடும்பங்களுக்கான நேரடி வெப்ப அலை பாதுகாப்பு தளம்",
        "city": "உங்கள் நகரத்தை உள்ளிடவும்",
        "button": "வெப்ப அபாயத்தை சரிபார்க்கவும்",
        "weather": "தற்போதைய வானிலை",
        "temperature": "வெப்பநிலை",
        "feels": "உணரப்படும் வெப்பம்",
        "humidity": "ஈரப்பதம்",
        "condition": "நிலை",
        "risk_meter": "வெப்ப அபாய அளவுகோல்",
        "risk_level": "வெப்ப அபாய நிலை",
        "alert": "பாதுகாப்பு எச்சரிக்கை",
        "tips": "வெப்ப பாதுகாப்பு குறிப்புகள்",
        "emergency": "அவசர உதவி",
        "voice": "குரல் எச்சரிக்கை",
        "warning_city": "தயவுசெய்து உங்கள் நகரத்தை உள்ளிடவும்.",
        "invalid_city": "நகரம் கிடைக்கவில்லை. சரியான நகரத்தை உள்ளிடவும்.",
        "footer": "இந்தியாவின் காலநிலை பாதுகாப்பிற்காக உருவாக்கப்பட்டது 🇮🇳"
    },

    "Hindi": {
        "title": "भारत के लिए हीटवेव सुरक्षा प्रणाली",
        "banner": "⚠️ भारतीय परिवारों के लिए रियल-टाइम हीटवेव सुरक्षा प्लेटफॉर्म",
        "city": "अपना शहर दर्ज करें",
        "button": "हीट जोखिम जांचें",
        "weather": "वर्तमान मौसम",
        "temperature": "तापमान",
        "feels": "महसूस तापमान",
        "humidity": "नमी",
        "condition": "स्थिति",
        "risk_meter": "हीट जोखिम मीटर",
        "risk_level": "हीट जोखिम स्तर",
        "alert": "सुरक्षा चेतावनी",
        "tips": "हीट सुरक्षा सुझाव",
        "emergency": "आपातकालीन सहायता",
        "voice": "आवाज़ चेतावनी",
        "warning_city": "कृपया अपना शहर दर्ज करें।",
        "invalid_city": "शहर नहीं मिला। कृपया सही शहर दर्ज करें।",
        "footer": "भारत में जलवायु सुरक्षा और जन जागरूकता के लिए बनाया गया 🇮🇳"
    }

}

# ---------------------------------------------------
# LANGUAGE SELECTION
# ---------------------------------------------------

language = st.selectbox(
    "🗣️ Select Language",
    ["English", "Tamil", "Hindi"]
)

t = translations[language]

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown("""
<style>

html, body, [class*="css"] {
    font-size: 16px;
}

h1 {
    font-size: 38px !important;
}

h3 {
    font-size: 22px !important;
}

.stButton button {
    width: 100%;
    height: 50px;
    font-size: 18px;
    border-radius: 10px;
    background-color: orange;
    color: white;
}

.stTextInput input {
    font-size: 16px;
}

.stSelectbox div {
    font-size: 16px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.markdown(
    f"""
    <h1 style='text-align:center; color:orange;'>
    🌡️ TempEase
    </h1>

    <h3 style='text-align:center;'>
    {t['title']}
    </h3>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------
# HERO WARNING BANNER
# ---------------------------------------------------

st.warning(t["banner"])

st.write("---")

# ---------------------------------------------------
# CITY INPUT
# ---------------------------------------------------

city = st.text_input(f"📍 {t['city']}")

# ---------------------------------------------------
# CENTER BUTTON
# ---------------------------------------------------

col1, col2, col3 = st.columns([1,2,1])

with col2:
    check = st.button(f"🔍 {t['button']}")

# ---------------------------------------------------
# MAIN LOGIC
# ---------------------------------------------------

if check:

    if city != "":

        # API URL
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)

        data = response.json()

        # INVALID CITY
        if data["cod"] != 200:

            st.error(f"❌ {t['invalid_city']}")

        else:

            # WEATHER DATA
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            feels_like = data["main"]["feels_like"]
            weather_condition = data["weather"][0]["main"]

            # ---------------------------------------------------
            # WEATHER ICONS
            # ---------------------------------------------------

            weather_icons = {
                "Clear": "☀️ Sunny",
                "Clouds": "☁️ Cloudy",
                "Rain": "🌧️ Rainy",
                "Thunderstorm": "⛈️ Storm",
                "Drizzle": "🌦️ Drizzle",
                "Mist": "🌫️ Misty",
                "Haze": "🌫️ Hazy",
                "Smoke": "🌫️ Smoky"
            }

            weather_display = weather_icons.get(
                weather_condition,
                weather_condition
            )

            # ---------------------------------------------------
            # WEATHER SECTION
            # ---------------------------------------------------

            st.subheader(f"🌤️ {t['weather']}")

            st.write(f"🌡️ {t['temperature']}: {temperature} °C")
            st.write(f"🥵 {t['feels']}: {feels_like} °C")
            st.write(f"💧 {t['humidity']}: {humidity}%")
            st.write(f"☁️ {t['condition']}: {weather_display}")

            st.write("---")

            # ---------------------------------------------------
            # HEAT RISK LOGIC
            # ---------------------------------------------------

            if temperature >= 40:

                risk_value = 90

                if language == "Tamil":
                    message = "அதிக வெப்பம் உள்ளது. வீட்டிற்குள் இருங்கள் மற்றும் அதிக தண்ணீர் குடிக்கவும்."

                elif language == "Hindi":
                    message = "अत्यधिक गर्मी है। घर के अंदर रहें और अधिक पानी पिएं।"

                else:
                    message = "Extreme heat detected. Stay indoors and drink water frequently."

                tips = [
                    "🥤 Drink plenty of water",
                    "🏠 Stay indoors",
                    "🧢 Wear light clothes",
                    "🚫 Avoid afternoon travel"
                ]

                st.error("⚠️ High Risk 🔴")

            elif temperature >= 30:

                risk_value = 60

                if language == "Tamil":
                    message = "தண்ணீர் குடித்து உடலை குளிர்ச்சியாக வைத்துக்கொள்ளுங்கள்."

                elif language == "Hindi":
                    message = "पानी पीते रहें और धूप से बचें।"

                else:
                    message = "Stay hydrated and avoid long sun exposure."

                tips = [
                    "💧 Stay hydrated",
                    "🌤️ Avoid direct sunlight",
                    "👕 Wear cotton clothes",
                    "😌 Take rest if tired"
                ]

                st.warning("⚠️ Moderate Risk 🟡")

            else:

                risk_value = 20

                if language == "Tamil":
                    message = "வானிலை பாதுகாப்பாக உள்ளது."

                elif language == "Hindi":
                    message = "मौसम सुरक्षित है।"

                else:
                    message = "Weather conditions are safe."

                tips = [
                    "✅ Safe weather",
                    "🚶 Outdoor activities are okay",
                    "💧 Stay hydrated"
                ]

                st.success("✅ Safe 🟢")

            # ---------------------------------------------------
            # RISK METER
            # ---------------------------------------------------

            st.subheader(f"📊 {t['risk_meter']}")

            st.progress(risk_value)

            st.write(f"{t['risk_level']}: {risk_value}%")

            st.write("---")

            # ---------------------------------------------------
            # SAFETY ALERT
            # ---------------------------------------------------

            st.subheader(f"📢 {t['alert']}")

            st.write(message)

            st.write("---")

            # ---------------------------------------------------
            # SAFETY TIPS
            # ---------------------------------------------------

            st.subheader(f"🛡️ {t['tips']}")

            for tip in tips:
                st.write(tip)

            st.write("---")

            # ---------------------------------------------------
            # EMERGENCY HELP
            # ---------------------------------------------------

            st.subheader(f"🚨 {t['emergency']}")

            st.write("📞 National Emergency: 112")
            st.write("🚑 Ambulance: 108")
            st.write("🔥 Fire Service: 101")

            st.write("---")

            # ---------------------------------------------------
            # VOICE ALERT
            # ---------------------------------------------------

            lang_code = {
                "English": "en",
                "Tamil": "ta",
                "Hindi": "hi"
            }

            tts = gTTS(
                text=message,
                lang=lang_code[language]
            )

            tts.save("alert.mp3")

            audio_file = open("alert.mp3", "rb")

            st.subheader(f"🔊 {t['voice']}")

            st.audio(audio_file.read(), format="audio/mp3")

    else:

        st.warning(f"⚠️ {t['warning_city']}")

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.write("---")

st.caption(t["footer"])