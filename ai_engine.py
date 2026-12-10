
import os
import json
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    try:
        import streamlit as st
        API_KEY = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        API_KEY = None

if not API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file or Streamlit Secrets.")

client = genai.Client(api_key=API_KEY)


def analyze_issue(title, description):

    prompt = f"""
    You are an expert software incident analysis assistant.

    Analyze the following software issue.

    Issue Title: {title}
    Issue Description: {description}

    Return ONLY valid JSON with these fields:

    {{
        "category": "Backend / Frontend / Database / API / Other",
        "severity": "Critical / High / Medium / Low",
        "root_cause": "Possible root cause",
        "keywords": ["keyword1", "keyword2"],
        "suggested_solutions": [
            "Solution 1",
            "Solution 2",
            "Solution 3"
        ],
        "developer_response": "Professional response to the developer"
    }}

    Do not include Markdown code blocks.
    If information is insufficient, clearly mention that the
    root cause is uncertain and further investigation is needed.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        result = response.text.strip()

        # Remove possible Markdown formatting
        if result.startswith("```"):
            result = result.replace("```json", "", 1)
            result = result.replace("```", "").strip()

        return json.loads(result)

    except json.JSONDecodeError:
        return {"error": "AI returned an invalid JSON response."}

    except Exception as e:
        return {"error": f"AI analysis failed: {str(e)}"}
