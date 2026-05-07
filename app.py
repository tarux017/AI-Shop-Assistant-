from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import time
from google import genai

app = Flask(__name__)
CORS(app) # This allows your frontend web page to communicate with this backend

# Replace with your actual Gemini API Key
client = genai.Client(api_key="YOUR_API_KEY_HERE")

def extract_transaction_data(voice_text, max_retries=3):
    prompt = f"""
    You are an expert data extraction assistant for a local shopkeeper's digital ledger.
    Your task is to analyze the following user input and extract the transaction details.
    The input might be in English, Hindi, or Hinglish.

    Input text: "{voice_text}"

    Please extract the following information and return ONLY a raw JSON object (no markdown, no extra text):
    {{
        "customer_name": "Name of the person, or null if not mentioned",
        "item": "The item bought or sold, or null if not mentioned",
        "amount": "The numerical amount (integer or float), or null if not mentioned",
        "transaction_type": "Must be exactly 'credit' (if the customer took items on udhaar/tab) or 'debit' (if the customer paid money/cash sale)"
    }}
    """
    
    for attempt in range(max_retries):
        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt
            )
            
            clean_json_string = response.text.strip().removeprefix("```json").removesuffix("```").strip()
            return json.loads(clean_json_string)
            
        except Exception as e:
            error_message = str(e)
            if "503" in error_message or "UNAVAILABLE" in error_message:
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)
                    continue
            return {"error": error_message}

# This is the API Endpoint that your website will call
@app.route('/api/process-transaction', methods=['POST'])
def process_transaction():
    data = request.get_json()
    
    # Check if the website actually sent text
    if not data or 'text' not in data:
        return jsonify({"error": "No text provided"}), 400
        
    voice_text = data['text']
    print(f"Received text from frontend: {voice_text}")
    
    # Send the text to Gemini
    result = extract_transaction_data(voice_text)
    
    # Send the structured JSON back to the website
    return jsonify(result)

if __name__ == '__main__':
    print("Starting AI Shop Assistant Backend on http://localhost:5000")
    app.run(debug=True, port=5000)