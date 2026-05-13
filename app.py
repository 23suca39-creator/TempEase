import streamlit as st
from gtts import gTTS
import requests

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="TempEase",
    page_icon="🌡️",
    layout="centered"
)

# =========================================================
# API KEY
# =========================================================

API_KEY = "99bd038f337331392de38468e57b88d5"

# =========================================================
# LANGUAGE TRANSLATIONS
# =========================================================

translations = {

    "English": {

        "title": "Heatwave Protection System for India",
        "choose_language": "Choose Language",
        "city": "Enter Your City",
        "button": "Check Heat Risk",

        "weather": "Current Weather",
        "temperature": "Temperature",
        "humidity": "Humidity",
        "wind": "Wind Speed",
        "feels": "Feels Like",
        "condition": "Condition",

        "risk": "Heat Risk Status",

        "tips": "Heat Safety Tips",

        "cooling": "Smart Cooling Advisor",

        "emergency": "Emergency Contacts",

        "voice": "Voice Alert",

        "invalid_city": "Invalid City Name",

        "enter_city": "Please enter your city.",

        "high": "High Risk 🔴",
        "moderate": "Moderate Risk 🟡",
        "safe": "Safe 🟢",

        "footer": "Climate Safety Platform for India"
    },

    "Tamil": {

        "title": "இந்தியாவிற்கான வெப்ப அலை பாதுகாப்பு அமைப்பு",
        "choose_language": "மொழியை தேர்வு செய்யவும்",
        "city": "உங்கள் நகரத்தை உள்ளிடவும்",
        "button": "வெப்ப அபாயத்தை சரிபார்க்கவும்",

        "weather": "தற்போதைய வானிலை",
        "temperature": "வெப்பநிலை",
        "humidity": "ஈரப்பதம்",
        "wind": "காற்றின் வேகம்",
        "feels": "உணரப்படும் வெப்பம்",
        "condition": "வானிலை நிலை",

        "risk": "வெப்ப அபாய நிலை",

        "tips": "வெப்ப பாதுகாப்பு குறிப்புகள்",

        "cooling": "சூடான நிலை ஆலோசனை",

        "emergency": "அவசர எண்கள்",

        "voice": "குரல் எச்சரிக்கை",

        "invalid_city": "தவறான நகர பெயர்",

        "enter_city": "தயவுசெய்து உங்கள் நகரத்தை உள்ளிடவும்.",

        "high": "அதிக அபாயம் 🔴",
        "moderate": "மிதமான அபாயம் 🟡",
        "safe": "பாதுகாப்பான நிலை 🟢",

        "footer": "இந்தியாவிற்கான காலநிலை பாதுகாப்பு தளம்"
    },

    "Hindi": {

        "title": "भारत के लिए हीटवेव सुरक्षा प्रणाली",
        "choose_language": "भाषा चुनें",
        "city": "अपना शहर दर्ज करें",
        "button": "हीट जोखिम जांचें",

        "weather": "वर्तमान मौसम",
        "temperature": "तापमान",
        "humidity": "नमी",
        "wind": "हवा की गति",
        "feels": "महसूस तापमान",
        "condition": "मौसम स्थिति",

        "risk": "हीट जोखिम स्थिति",

        "tips": "हीट सुरक्षा सुझाव",

        "cooling": "स्मार्ट कूलिंग सलाह",

        "emergency": "आपातकालीन संपर्क",

        "voice": "आवाज़ चेतावनी",

        "invalid_city": "अमान्य शहर का नाम",

        "enter_city": "कृपया अपना शहर दर्ज करें।",

        "high": "उच्च जोखिम 🔴",
        "moderate": "मध्यम जोखिम 🟡",
        "safe": "सुरक्षित 🟢",

        "footer": "भारत के लिए जलवायु सुरक्षा मंच"
    }
}

# =========================================================
# LANGUAGE SELECTOR
# =========================================================

language = st.selectbox(
    "🌐 Choose Language",
    ["English", "Tamil", "Hindi"]
)

t = translations[language]

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
    background-color: #f4f8fb;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.title {
    text-align: center;
    color: #e76f51;
    font-size: 60px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #2c3e50;
    font-size: 26px;
    margin-bottom: 30px;
}

.card {
    background-color: white;
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.stButton button {
    width: 100%;
    height: 50px;
    border-radius: 12px;
    border: none;
    background-color: #e76f51;
    color: white;
    font-size: 18px;
}

.footer {
    text-align: center;
    color: gray;
    padding: 20px;
    font-size: 15px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# TITLE SECTION
# =========================================================

st.markdown("""
<div class="title">
🌡️ TempEase
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="subtitle">
{t['title']}
</div>
""", unsafe_allow_html=True)

# =========================================================
# INPUT SECTION
# =========================================================

st.markdown('<div class="card">', unsafe_allow_html=True)

city = st.text_input(
    f"📍 {t['city']}"
)

search = st.button(
    f"🔍 {t['button']}"
)

st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# WEATHER LOGIC
# =========================================================

if search:

    if city != "":

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)

        data = response.json()

        if data["cod"] != 200:

            st.error(f"❌ {t['invalid_city']}")

        else:

            # =========================================================
            # WEATHER DATA
            # =========================================================

            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            feels_like = data["main"]["feels_like"]
            wind_speed = data["wind"]["speed"]
            condition = data["weather"][0]["main"]

            # =========================================================
            # WEATHER DISPLAY
            # =========================================================

            st.markdown('<div class="card">', unsafe_allow_html=True)

            st.subheader(f"🌤️ {t['weather']}")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    f"🌡️ {t['temperature']}",
                    f"{temperature} °C"
                )

                st.metric(
                    f"💧 {t['humidity']}",
                    f"{humidity}%"
                )

                st.metric(
                    f"🌬️ {t['wind']}",
                    f"{wind_speed} m/s"
                )

            with col2:

                st.metric(
                    f"🥵 {t['feels']}",
                    f"{feels_like} °C"
                )

                st.metric(
                    f"☁️ {t['condition']}",
                    condition
                )

            st.markdown('</div>', unsafe_allow_html=True)

            # =========================================================
            # HEAT RISK ANALYSIS
            # =========================================================

            st.markdown('<div class="card">', unsafe_allow_html=True)

            st.subheader(f"⚠️ {t['risk']}")

            # =========================================================
            # HIGH RISK
            # =========================================================

            if temperature >= 40:

                st.error(t["high"])

                risk_value = 95

                if language == "Tamil":

                    message = "அதிக வெப்பம் கண்டறியப்பட்டுள்ளது. வீட்டிற்குள் இருங்கள் மற்றும் அதிக தண்ணீர் குடிக்கவும்."

                    tips = [
                        "🥤 அடிக்கடி தண்ணீர் குடிக்கவும்",
                        "🏠 மதிய நேரத்தில் வீட்டிற்குள் இருங்கள்",
                        "🧢 இலகுரக நிற ஆடைகளை அணியுங்கள்",
                        "🚫 வெளிப்புற செயல்களை தவிர்க்கவும்"
                    ]

                    cooling = [
                        "❄️ தேவையான போது மட்டுமே ஏசி பயன்படுத்தவும்",
                        "🌙 இரவு நேரத்தில் ஏசி பயன்படுத்துவது மின்சாரத்தை சேமிக்கும்",
                        "🪟 பகலில் திரைகளை மூடி வையுங்கள்"
                    ]

                    emergency_1 = "📞 தேசிய அவசர உதவி : 112"
                    emergency_2 = "🚑 ஆம்புலன்ஸ் : 108"
                    emergency_3 = "🔥 தீயணைப்பு சேவை : 101"

                elif language == "Hindi":

                    message = "अत्यधिक गर्मी पाई गई है। घर के अंदर रहें और अधिक पानी पिएं।"

                    tips = [
                        "🥤 बार-बार पानी पिएं",
                        "🏠 दोपहर में घर के अंदर रहें",
                        "🧢 हल्के रंग के कपड़े पहनें",
                        "🚫 बाहरी गतिविधियों से बचें"
                    ]

                    cooling = [
                        "❄️ आवश्यकता होने पर ही एसी का उपयोग करें",
                        "🌙 रात में एसी चलाने से बिजली बचती है",
                        "🪟 दिन में पर्दे बंद रखें"
                    ]

                    emergency_1 = "📞 राष्ट्रीय आपातकालीन सेवा : 112"
                    emergency_2 = "🚑 एम्बुलेंस : 108"
                    emergency_3 = "🔥 अग्निशमन सेवा : 101"

                else:

                    message = "Extreme heat detected. Stay indoors and drink plenty of water."

                    tips = [
                        "🥤 Drink water frequently",
                        "🏠 Stay indoors during afternoon",
                        "🧢 Wear light-colored clothes",
                        "🚫 Avoid outdoor activities"
                    ]

                    cooling = [
                        "❄️ Use AC only when necessary",
                        "🌙 Running AC at night saves electricity",
                        "🪟 Keep curtains closed during daytime"
                    ]

                    emergency_1 = "📞 National Emergency : 112"
                    emergency_2 = "🚑 Ambulance : 108"
                    emergency_3 = "🔥 Fire Service : 101"

            # =========================================================
            # MODERATE RISK
            # =========================================================

            elif temperature >= 30:

                st.warning(t["moderate"])

                risk_value = 60

                if language == "Tamil":

                    message = "தண்ணீர் குடித்து உடலை குளிர்ச்சியாக வைத்துக்கொள்ளுங்கள்."

                    tips = [
                        "💧 போதுமான தண்ணீர் குடிக்கவும்",
                        "🌤️ நேரடி வெயிலை தவிர்க்கவும்",
                        "👕 பருத்தி ஆடைகள் அணியுங்கள்",
                        "😌 இடைவெளியில் ஓய்வு எடுத்துக்கொள்ளுங்கள்"
                    ]

                    cooling = [
                        "🌀 விசிறி காற்றோட்டத்தை பயன்படுத்தவும்",
                        "💡 பயன்படுத்தாத மின்சாதனங்களை அணைக்கவும்",
                        "🌿 உள்ளரங்க செடிகள் வளர்க்கவும்"
                    ]

                    emergency_1 = "📞 தேசிய அவசர உதவி : 112"
                    emergency_2 = "🚑 ஆம்புலன்ஸ் : 108"
                    emergency_3 = "🔥 தீயணைப்பு சேவை : 101"

                elif language == "Hindi":

                    message = "पानी पीते रहें और धूप से बचें।"

                    tips = [
                        "💧 पर्याप्त पानी पिएं",
                        "🌤️ सीधी धूप से बचें",
                        "👕 सूती कपड़े पहनें",
                        "😌 नियमित आराम करें"
                    ]

                    cooling = [
                        "🌀 पंखे का उपयोग करें",
                        "💡 अनुपयोगी उपकरण बंद करें",
                        "🌿 घर के अंदर पौधे रखें"
                    ]

                    emergency_1 = "📞 राष्ट्रीय आपातकालीन सेवा : 112"
                    emergency_2 = "🚑 एम्बुलेंस : 108"
                    emergency_3 = "🔥 अग्निशमन सेवा : 101"

                else:

                    message = "Stay hydrated and avoid long sun exposure."

                    tips = [
                        "💧 Stay hydrated",
                        "🌤️ Avoid direct sunlight",
                        "👕 Wear cotton clothes",
                        "😌 Take regular breaks"
                    ]

                    cooling = [
                        "🌀 Use fan ventilation",
                        "💡 Switch off unused appliances",
                        "🌿 Keep indoor plants for cooling"
                    ]

                    emergency_1 = "📞 National Emergency : 112"
                    emergency_2 = "🚑 Ambulance : 108"
                    emergency_3 = "🔥 Fire Service : 101"

            # =========================================================
            # SAFE
            # =========================================================

            else:

                st.success(t["safe"])

                risk_value = 20

                if language == "Tamil":

                    message = "வானிலை பாதுகாப்பாக உள்ளது."

                    tips = [
                        "✅ வானிலை பாதுகாப்பாக உள்ளது",
                        "🚶 வெளிப்புற செயல்கள் பாதுகாப்பானவை",
                        "💧 தொடர்ந்து தண்ணீர் குடிக்கவும்"
                    ]

                    cooling = [
                        "🌤️ இயற்கை காற்றோட்டம் போதுமானது",
                        "⚡ தேவையற்ற மின்சார பயன்பாட்டை குறைக்கவும்"
                    ]

                    emergency_1 = "📞 தேசிய அவசர உதவி : 112"
                    emergency_2 = "🚑 ஆம்புலன்ஸ் : 108"
                    emergency_3 = "🔥 தீயணைப்பு சேவை : 101"

                elif language == "Hindi":

                    message = "मौसम सुरक्षित है।"

                    tips = [
                        "✅ मौसम सुरक्षित है",
                        "🚶 बाहरी गतिविधियां सुरक्षित हैं",
                        "💧 पानी पीते रहें"
                    ]

                    cooling = [
                        "🌤️ प्राकृतिक वेंटिलेशन पर्याप्त है",
                        "⚡ बिजली की बचत करें"
                    ]

                    emergency_1 = "📞 राष्ट्रीय आपातकालीन सेवा : 112"
                    emergency_2 = "🚑 एम्बुलेंस : 108"
                    emergency_3 = "🔥 अग्निशमन सेवा : 101"

                else:

                    message = "Weather conditions are safe."

                    tips = [
                        "✅ Weather conditions are comfortable",
                        "🚶 Outdoor activities are safe",
                        "💧 Continue staying hydrated"
                    ]

                    cooling = [
                        "🌤️ Natural ventilation is enough",
                        "⚡ Save electricity when possible"
                    ]

                    emergency_1 = "📞 National Emergency : 112"
                    emergency_2 = "🚑 Ambulance : 108"
                    emergency_3 = "🔥 Fire Service : 101"

            # =========================================================
            # RISK BAR
            # =========================================================

            st.progress(risk_value)

            st.info(message)

            st.markdown('</div>', unsafe_allow_html=True)

            # =========================================================
            # SAFETY TIPS
            # =========================================================

            st.markdown('<div class="card">', unsafe_allow_html=True)

            st.subheader(f"🛡️ {t['tips']}")

            for tip in tips:

                st.write(tip)

            st.markdown('</div>', unsafe_allow_html=True)

            # =========================================================
            # SMART COOLING ADVISOR
            # =========================================================

            st.markdown('<div class="card">', unsafe_allow_html=True)

            st.subheader(f"❄️ {t['cooling']}")

            for item in cooling:

                st.write(item)

            st.markdown('</div>', unsafe_allow_html=True)

            # =========================================================
            # EMERGENCY CONTACTS
            # =========================================================

            st.markdown('<div class="card">', unsafe_allow_html=True)

            st.subheader(f"🚨 {t['emergency']}")

            st.write(emergency_1)
            st.write(emergency_2)
            st.write(emergency_3)

            st.markdown('</div>', unsafe_allow_html=True)

            # =========================================================
            # VOICE ALERT
            # =========================================================

            st.markdown('<div class="card">', unsafe_allow_html=True)

            st.subheader(f"🔊 {t['voice']}")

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

            st.audio(audio_file.read(), format="audio/mp3")

            st.markdown('</div>', unsafe_allow_html=True)

    else:

        st.warning(f"⚠️ {t['enter_city']}")

# =========================================================
# FOOTER
# =========================================================

st.markdown(f"""
<hr>

<div class="footer">
© 2026 TempEase | {t["footer"]} 🇮🇳
</div>
""", unsafe_allow_html=True)