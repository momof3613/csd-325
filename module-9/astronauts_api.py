# Name: Ajanae Stanback
# Assignment: Module 9.2 - APIs
# Date: November 26, 2026
# Description: Connect to the OpenNotify API
# and retrieve current astronaut information.

import requests

# Test the API connection.
response = requests.get(
    "http://api.open-notify.org/astros.json",
    timeout=30
)

print("API Connection Status:")
print(response.status_code)
# Check that the API request was successful.
response.raise_for_status()

# Convert the API response to Python data.
data = response.json()

# Display the unformatted response.
print("\nUnformatted API Response:")
print(data)

# Display the formatted response.
print("\nFormatted API Response:")

import json

print(json.dumps(data, indent=4))

# Display the current astronauts.
print("\nCurrent Astronauts in Space:")

for astronaut in data["people"]:
    print(astronaut["name"] + " - " + astronaut["craft"])

print("\nTotal Astronauts:", data["number"])
