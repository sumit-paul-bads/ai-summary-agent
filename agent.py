import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Client setup
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def run_ai_agent(prompt_text):
    """
    Capability: Text Summarization
    """
    try:
        # UPDATED: Using gemini-2.5-flash to fix the 404 error
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=f"Summarize the following text: {prompt_text}"
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"