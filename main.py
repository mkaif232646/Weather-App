from weather import get_weather

while True:
    city = input("\nEnter city name (or type 'exit' to quit): ")

    if city.lower() == "exit":
        print("\nThank you for using the Weather App!")
        break

    data = get_weather(city)

    if data:
        print("\n==========================================")
        print("             WEATHER REPORT")
        print("==========================================")
        print(f"📍 City           : {data['location']['name']}")
        print(f"🌍 Country        : {data['location']['country']}")
        print(f"🕒 Local Time     : {data['location']['localtime']}")
        print(f"🌡 Temperature    : {data['current']['temp_c']} °C")
        print(f"🤒 Feels Like     : {data['current']['feelslike_c']} °C")
        print(f"💧 Humidity       : {data['current']['humidity']} %")
        print(f"🌬 Wind Speed     : {data['current']['wind_kph']} km/h")
        print(f"🧭 Wind Direction : {data['current']['wind_dir']}")
        print(f"🌫 Pressure       : {data['current']['pressure_mb']} mb")
        print(f"☁ Cloud Cover    : {data['current']['cloud']} %")
        print(f"👁 Visibility     : {data['current']['vis_km']} km")
        print(f"🌞 UV Index       : {data['current']['uv']}")
        print(f"🌤 Condition      : {data['current']['condition']['text']}")
        print(f"🕘 Last Updated   : {data['current']['last_updated']}")
        print("==========================================")

    else:
        print("\n❌ City not found! Please try again.")