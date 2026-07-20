import requests
import os
from obtain_key import getkey

key=getkey('GROQ_API_KEY')



url = "https://api.groq.com/openai/v1/models"

headers = {
    "Authorization": f"Bearer {key}",
    "Content-Type": "application/json"
}

response = requests.get(url, headers=headers)

print(response.json())