import requests

url = "http://localhost:11434/api/tags"

response = requests.get(url, timeout=10)

print(response.status_code)
print(response.json())