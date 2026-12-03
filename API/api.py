import json

with open("API/api_data.json", "r") as file:
    data = json.load(file)

print(data)
