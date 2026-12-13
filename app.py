import streamlit as st
import pandas as pd
from weather_api import call_geo_code, call_weather, get_weekly_forecast
weather_codes = {
	"0": "Clear sky",
	"1": "Mainly clear",
	"2": "Partly cloudy",
	"3": "Overcast",
    "48": "Depositing rime fog",
	"45": "Fog",
	"51": "Light drizzle",
	"53": "Moderate drizzle",
	"55": "Dense drizzle",
	"56": "Light freezing drizzle",
	"57": "Dense freezing drizzle",
	"61": "Slight rain",
	"63": "Moderate rain",
	"65": "Heavy rain",
	"66": "Light freezing rain",
	"67": "Heavy freezing rain",
	"71": "Slight snowfall",
	"73": "Moderate snowfall",
	"75": "Heavy snowfall",
	"77": "Snow grains",
	"80": "Slight rain showers",
	"81": "Moderate rain showers",
	"82": "Violent rain showers",
	"85": "Slight snow showers",
	"86": "Heavy snow showers",
	"95": "Thunderstorm",
	"96": "Thunderstorm with slight hail",
	"97": "Heavy thunderstorm",
	"99": "Thunderstorm with heavy hail"

}
st.set_page_config(
    page_title = "No Name Yet",
    page_icon= "🌤️",
    layout="wide"

)
if "cities" not in st.session_state:
    st.session_state.cities = []
if "search_status" not in st.session_state:
    st.session_state.search_status = False
if "search_query" not in st.session_state:
    st.session_state.search_query = ""
if "coordinates" not in st.session_state:
    st.session_state.coordinates = {}
if "weather" not in st.session_state:
    st.session_state.weather = {}
st.markdown("""
<style>
.current-weather-card{
    width: 100%;
    background-color: #1F2937;
    padding: 20px;
    border-radius: 12px;
    color: #F9FAFB;
    border-left: 5px solid #38BDF8;
    margin-bottom: 20px;
    
}
.weather-data-card{
    background-color:#1F2937;
    padding: 20px;
    border-radius: 12px;
    color: #F9FAFB;
    border-left: 5px solid #38BDF8;
    margin-bottom: 20px;
}
.stApp{
    background-color: #0B1120;
}
h1, h2, h3, p {
     color: #F8FAFC !important;
}
[data-testid = "stSpinner"]{
    color: #F8FAFC;
}
[data-testid ="stSidebar"]{
    background-color:#111827;
    color:#F8FAFC;
    accent-color:#38BDF8;
    border-color:#263449;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color:#F8FAFC !important;
}
</style>
""", unsafe_allow_html = True)
st.sidebar.title("Explore")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard","7 Day Data","No Name AI Assistant"],
    
)
if page == "Dashboard":
    st.title("DASHBOARD")

    if not st.session_state.search_status:

        with st.form("city_search"):
            city = st.text_input(
                "Search for a city",
                placeholder="e.g London"
            )

            submitted = st.form_submit_button("Search")

        if submitted:
            if not city.strip():
                st.warning("Please enter a city.")

            else:
                try:
                    with st.spinner("Searching for city..."):
                        coordinates = call_geo_code(city)

                        if coordinates is None:
                            st.error("City not found!")

                        else:
                            latitude = coordinates[0]
                            longitude = coordinates[1]
                            st.session_state.coordinates[city] = {}
                            st.session_state.coordinates[city]["latitude"] = latitude
                            st.session_state.coordinates[city]["longitude"] = longitude
                            data = call_weather(latitude, longitude)

                            if data is None or "current" not in data:
                                st.error("Unable to retrieve weather!")

                            else:
                                st.session_state.cities.append(city)
                                st.session_state.search_query = city
                                st.session_state.search_status = True
                                st.session_state.weather[city] = {}
                                st.session_state.weather[city]["temperature"] = data["current"]["temperature_2m"]
                                st.session_state.weather[city]["humidity"] = data["current"]["relative_humidity_2m"]
                                st.session_state.weather[city]["feel_like"] = data["current"]["apparent_temperature"]
                                st.session_state.weather[city]["wind_speed"] = data["current"]["wind_speed_10m"]
                                st.session_state.weather[city]["uv_index"] = data["current"]["uv_index"]
                                st.session_state.weather[city]["weather_code_num"] = data["current"]["weather_code"]
                                

                                st.rerun()

                except Exception as e:
                    st.error(f"Something went wrong: {e}")

    else:
        city = st.session_state.search_query
        if city not in st.session_state.weather:
            coordinates = st.session_state.coordinates.get(city)
            if coordinates is None:
                geo_data = call_geo_code(city)
                if geo_data is None:
                    st.error("City not Found!")
                    st.stop()
                else:
                    latitude = geo_data[0]
                    longitude = geo_data[1]
                    st.session_state.coordinates[city] = {}
                    st.session_state.coordinates[city]["latitude"] = latitude
                    st.session_state.coordinates[city]["longitude"] = longitude
            else:
                latitude = coordinates["latitude"]
                longitude = coordinates["longitude"]
            data = call_weather(latitude, longitude)
            if data is None or "current" not in data:
                st.error("Weather couldn't be retrieved!")
                st.stop()
            else:
                st.session_state.weather[city] = {}
                st.session_state.weather[city]["temperature"] = data["current"]["temperature_2m"]
                st.session_state.weather[city]["humidity"] = data["current"]["relative_humidity_2m"]
                st.session_state.weather[city]["feel_like"] = data["current"]["apparent_temperature"]
                st.session_state.weather[city]["wind_speed"] = data["current"]["wind_speed_10m"]
                st.session_state.weather[city]["uv_index"] = data["current"]["uv_index"]
                st.session_state.weather[city]["weather_code_num"] = data["current"]["weather_code"]
        with st.spinner("Loading..."):
            latitude = st.session_state.coordinates[city]["latitude"]
            longitude = st.session_state.coordinates[city]["longitude"]
            data = st.session_state.weather[city]
            temperature = data["temperature"]
            humidity = data["humidity"]
            feel_like_temp = data["feel_like"]
            wind_speed = data["wind_speed"]
            uv_index = data["uv_index"]
            weather_code_num = data["weather_code_num"]

            condition = weather_codes.get(
                str(weather_code_num),
                "Unknown Weather Code"
            )
                    
            st.markdown(
            """
            <div style="text-align: center; font-size: 12px; color: gray;">
                Weather data by
                <a href="https://open-meteo.com/"
                    target="_blank"
                    style="color: gray;">
                    Open-Meteo.com
                </a>
                |
                <a href="https://creativecommons.org/licenses/by/4.0/"
                    target="_blank"
                    style="color: gray;">
                    CC BY 4.0
                </a>
            </div>
            """,
            unsafe_allow_html=True
                )

            st.subheader(f"Weather for {city}")
            st.markdown(f"""
                <div class="current-weather-card">
                    <h2>{temperature}F</h2>
                        <p>{condition}</p>
                    </div>
                    """, unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
                <div class="weather-data-card">
                    <h2>{humidity} %</h2>
                    <p>Humidity</p>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                    st.markdown(f"""
                    <div class="weather-data-card">
                        <p>Feels Like</p>
                        <h2>{feel_like_temp} °F</h2>
                    </div>
                    """, unsafe_allow_html=True)
            col3, col4 = st.columns(2)
            with col3:
                st.markdown(f"""
                <div class = "weather-data-card">
                    <h2>{uv_index}</h2>
                    <p>UV Index</p>
                </div>
                """, unsafe_allow_html = True)
            with col4:
                st.markdown(f"""
                <div class = "weather-data-card">
                    <h2>{wind_speed}</h2>
                    <p>Wind Speed</p>
                </div>
                """, unsafe_allow_html = True)
        options = ["Choose another city"] + st.session_state.cities
        choice = st.selectbox(
            "History",
            options,
            index = None,
            placeholder = "Choose a city"
        )
        if choice == "Choose another city":
            st.session_state.search_status = False
            st.session_state.search_query = ""
            st.rerun()
        elif choice is not None and choice != st.session_state.search_query:
            st.session_state.search_query = choice
            st.session_state.search_status = True
            st.rerun()

elif page == "7 Day Data":
    options = ["Choose another city"] + st.session_state.cities
    choice = st.selectbox(
        "Choose an already searched city or choose another city",
        options,
        index = None,
        placeholder = "Choose another city"
    )
    if choice == "Choose another city":
        with st.form("weekly_weather_search"):
            another_city = st.text_input("Search a city.")
            submitted = st.form_submit_button("Search")
        if submitted:
            with st.spinner():
                if another_city.strip():
                    coordinates = call_geo_code(another_city)
                    if coordinates is not None:
                        latitude = coordinates[0]
                        longitude = coordinates[1]
                        st.session_state.coordinates[another_city] = {}
                        st.session_state.coordinates[another_city]["latitude"] = latitude
                        st.session_state.coordinates[another_city]["longitude"] = longitude
                        daily_data = get_weekly_forecast(latitude, longitude)
                        if daily_data is not None and "daily" in daily_data:
                            st.session_state.cities.append(another_city)
                            daily = daily_data["daily"]
                            df = pd.DataFrame(daily)
                            df = df.rename(columns = {
                                "temperature_2m_max": "High",
                                "temperature_2m_min": "Low",
                                "precipitation_sum": "Amount of Precipitation(Inches)",
                                "precipitation_probability_max": "Highest Chance of Precipitation",
                                "wind_speed_10m_max": "Maximum Wind Speed"
                            })
                            st.dataframe(df)
                        else:
                            st.error("Couldn't retrieve weather!")
                    else:
                        st.error("City not found!")
    elif choice is not None:
        latitude = st.session_state.coordinates[choice]["latitude"]
        longitude = st.session_state.coordinates[choice]["longitude"]
        daily_data = get_weekly_forecast(latitude, longitude)
        if daily_data is not None and "daily" in daily_data:
            daily = daily_data["daily"]
            df = pd.DataFrame(daily)
            df = df.rename(columns = {
                "temperature_2m_max": "High",
                "temperature_2m_min": "Low",
                "precipitation_sum": "Amount of Precipitation(Inches)",
                "precipitation_probability_max": "Highest Chance of Precipitation",
                "wind_speed_10m_max": "Maximum Wind Speed"
            })
            st.dataframe(df)
        else:
            st.error("Couldn't retrieve weather!")

else:
    st.title("Meet AI Assistant")

