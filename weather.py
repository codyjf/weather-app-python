import requests

def get_weather(city_name, api_key):
    """
    Given a city name and an API key, make a GET request to the WeatherAPI
    to retrieve the current weather data for that city. Return the JSON response as a
    dictionary.
    """

    url = "https://api.weatherapi.com/v1/current.json"
    params = {"q": city_name, "key": api_key}

    try:
        response = requests.get(url, params=params, timeout=10)
    except requests.RequestException as e:
        print(f"\nNetwork error: {e}")
        return None, "NETWORK_ERROR"

    if response.status_code == 200:
        try:
            return response.json(), "SUCCESS"
        except ValueError:
            print("Failed to parse JSON response")
            return None, "JSON_PARSE_ERROR"
    elif response.status_code == 400:
        print(f"\nBad request: The city '{city_name}' was not found.")
        return None, "CITY_NOT_FOUND"
    elif response.status_code == 401 or response.status_code == 403:
        print("\nAuthentication error: Invalid API key.")
        return None, "AUTH_ERROR"
    else:
        print(f"\nAPI error {response.status_code}: {response.reason}")
        return None, f"API_ERROR_{response.status_code}"

def display_weather(data):
    """
    Given a JSON dictionary returned by get_weather, extract temperature,
    humidity, and weather description into variables and print them.
    """
    # Extract fields explicitly into variables
    current_block = data.get("current", {})
    temperature = current_block.get("temp_f")
    humidity = current_block.get("humidity")
    condition_block = current_block.get("condition", {})
    description = condition_block.get("text")

    # Prepare display-friendly strings
    if isinstance(temperature, (int, float)):
        temperature_display = f"{temperature:.1f}"
    else:
        temperature_display = "N/A"

    if isinstance(humidity, (int, float)):
        humidity_display = f"{humidity}%"
    else:
        humidity_display = "N/A"

    description_display = description.title() if isinstance(description, str) else "N/A"

    # Print with clean formatting
    print("\n--- Current weather ---")
    print(f"  Temperature : {temperature_display}")
    print(f"  Humidity    : {humidity_display}")
    print(f"  Description : {description_display}")
    print("-----------------------\n")

if __name__ == "__main__":
    print("===================================")
    print("Welcome to the Weather App!")
    print("===================================\n")

    API_KEY = input("Enter WeatherAPI key: ")

    while True:

        city = input("Enter city name: ")
        weather_data, status = get_weather(city, API_KEY)

        if status == "SUCCESS":
            display_weather(weather_data)
        elif status == "CITY_NOT_FOUND":
            print("Failed to retrieve weather data. Please try again.\n")
        elif status in ["AUTH_ERROR", "NETWORK_ERROR", "JSON_PARSE_ERROR"]:
            print("An error occurred while fetching weather data. Please check your API key and network connection.\n")
            break
        else:
            print("An unexpected error occurred. Please try again later.\n")
            break
        
        cont = input("Do you want to check another city? (y/n): ").strip().lower()

        if cont != 'y':
            print("\nThank you for using the Weather App. Goodbye!\n")
            break