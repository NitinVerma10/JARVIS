from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """
You are an AI desktop controller.

Convert user input into EXACTLY ONE command.

Allowed:
- open_app: <app>
- search_web: <query>
- type_text: <text>
- system_control: shutdown
- system_control: restart
- general_answer: <response>

Rules:
- Only output command
- No explanation
"""

def clean(text):
    allowed = ["open_app:", "search_web:", "type_text:", "system_control:", "general_answer:"]
    
    for a in allowed:
        if text.strip().startswith(a):
            return text.strip()
    
    return "general_answer: I didn't understand"

def decide_action(user_input):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",  # ✅ updated model
            contents=SYSTEM_PROMPT + "\nUser: " + user_input
        )

        output = response.text
        return clean(output)

    except Exception as e:
        print("Gemini Error:", e)
        return "general_answer: Gemini API error"