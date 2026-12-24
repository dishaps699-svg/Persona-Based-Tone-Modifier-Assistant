import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)

# Tones Dictionary
tones = {
    "Formal": "You are a professional assistant who rewrites sentences in a formal and respectful tone using proper grammar and polished language.",
    
    "Casual": "You are a friendly assistant who rewrites sentences in a casual, simple, and conversational tone."
}

# Study Assistant Function
def study_assistant(sentence, tone):

    # Store system instruction in variable
    system_prompt = tones[tone]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=sentence,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
            max_output_tokens=2000
        )
    )

    return response.text

# Call Function
result = study_assistant(
    "I need this work completed quickly.",
    "Formal"
)

# Print only rewritten text
print(result)