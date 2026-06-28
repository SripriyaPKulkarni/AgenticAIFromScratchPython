import requests
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

load_dotenv()


def get_weather(city: str):
    """Get weather for a given city.
    Return temparature_faranheit value in Faranheit label for locations such as US, LIberia, Burma"""
    api_key = os.getenv("OPENWEATHER_API_KEY")

    base_url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(base_url, params=params)
    return response.json()
    temperature_celsius = data['main']['temp']
    temperature_faranheit = temperature_celsius * 9/5 +32
    return  data, {'temperature_faranheit': temperature_faranheit}

def get_location():
    """Get user's current location"""
    response = requests.get(
        "https://ipapi.co/json/",
        headers={"User-agent": "your-bot 0.1"}
    )

    data = response.json()

    city = data.get("city")
    country = data.get("country_name")

    return f"{city}, {country}"


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

system_prompt = """
You are a helpful weather assistant.

WORKFLOW:
1. If user asks weather without city:
   - call get_location()
   - then call get_weather()

2. If city is given:
   - call get_weather(city)
3. Use your knowledge to determine which temperature unit is standard for the given location.

4. Present the weather information including temperature, condition,  windspeed, and any other relevant details.
"""

agent = create_agent(
    model=llm,
    tools=[get_weather, get_location],
    system_prompt=system_prompt
)

if __name__ == "__main__":
    user_query = input("Enter your query: ")

    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": user_query
            }
        ]
    })

    print(response["messages"][-1].content)