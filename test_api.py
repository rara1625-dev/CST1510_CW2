import requests

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}

response = requests.get(URL, params=PARAMS, timeout=15)

print("Status:", response.status_code)
print(response.text[:300])
