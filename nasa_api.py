
import requests
import json

url = "https://science.nasa.gov/wp-json/wp/v2/apod-basic/"

try:
    response = requests.get(url, timeout=30)

    print("Status code:", response.status_code)

    if response.status_code == 200:
        nasa_data = response.json()

        print("NASA API connection successful!")
        print("Total records received:", len(nasa_data))

        # Save NASA data into JSON file
        with open("data/nasa_reference_data.json", "w", encoding="utf-8") as file:
            json.dump(nasa_data, file, indent=4, ensure_ascii=False)

        print("NASA data saved successfully!")

    else:
        print("Request failed:", response.status_code)

except requests.exceptions.RequestException as error:
    print("Connection error:", error)
