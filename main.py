import google.generativeai as genai
import os

# Securely fetch the key from your environment
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Initialize the model (Gemini 1.5 Flash is great for speed/cost)
model = genai.GenerativeModel('models/gemini-2.5-flash')

# Generate a response
response = model.generate_content("Give me a 3-step plan for learning Python.")
print(response.text)