import os
from google import genai

os.environ["GOOGLE_API_KEY"] = "AIzaSyAUS-A5lbIh7U_amO2nHzVx0DR25ArDpy8"
client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Say hello!"
)

print(response.text)