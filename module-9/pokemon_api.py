# Name: Ajanae Stanback
# Assignment: Module 9.2 - APIs
# Date: November 26, 2026
# Description: Retrieve and display Pokemon
# information using the PokeAPI.

import requests
import json

# Test the API connection.
response = requests.get(
    "https://pokeapi.co/api/v2/pokemon/pikachu",
    timeout=30
)

print("API Connection Status:")
print(response.status_code)

response.raise_for_status()

# Convert the response to Python data.
data = response.json()

# Display the unformatted response.
print("\nUnformatted API Response:")
print(response.text)

# Display the formatted response.
print("\nFormatted API Response:")
print(json.dumps(data, indent=4))

# Display selected Pokemon information.
print("\nPokemon Information:")
print("Name:", data["name"].title())
print("Pokemon ID:", data["id"])
print("Height:", data["height"])
print("Weight:", data["weight"])
print("Base Experience:", data["base_experience"])

print("\nPokemon Types:")

for pokemon_type in data["types"]:
    print(pokemon_type["type"]["name"].title())
