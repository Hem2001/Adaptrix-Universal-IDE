import os
import json
import requests

# Your Verified API Key
API_KEY = "AIzaSyDEF59tQ_SMsS6_S00ro2W7TEtcwv8DGQQ"

# FORCING the v1 Stable Production URL for the 2026 Model
# gemini-2.5-flash-lite is the current most stable and fastest model for coding
API_URL = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash-lite:generateContent?key={API_KEY}"

def refactor_whole_file(code_content):
    if not code_content.strip():
        return json.dumps({"refactored_code": "", "summary": "Empty file.", "category": "Error"})

    prompt = f"""You are a Senior AI Engineer. Refactor this code for readability and efficiency.
    You must return ONLY a raw JSON object. Do not include markdown or extra text.
    
    Format:
    {{
        "refactored_code": "code string",
        "summary": "2-line summary",
        "category": "Success",
        "language": "python"
    }}

    Code:
    {code_content}"""

    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }],
        "generationConfig": {
            "temperature": 0.1
        }
    }

    try:
        response = requests.post(
            API_URL, 
            json=payload, 
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        res_data = response.json()

        if response.status_code != 200:
            return json.dumps({
                "refactored_code": "",
                "summary": f"API Error {response.status_code}: {res_data.get('error', {}).get('message')}",
                "category": "APIError"
            })

        # Final cleaning to ensure UI receives perfect JSON
        raw_output = res_data['candidates'][0]['content']['parts'][0]['text']
        clean_json = raw_output.replace("```json", "").replace("```", "").strip()
        return clean_json

    except Exception as e:
        return json.dumps({
            "refactored_code": "",
            "summary": f"System Error: {str(e)}",
            "category": "APIError"
        })