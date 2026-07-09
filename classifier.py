import os
import json
from groq import Groq

# Initialize the Groq client
# Make sure your GROQ_API_KEY is set in your environment variables
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

def classify_request(request_text: str) -> dict:
    """
    Uses Groq API and Llama 3 to classify the incoming request.
    Returns a dictionary with 'type' and 'urgency'.
    """
    prompt = f"""
    Analyze the following customer request and classify it into one of three categories:
    1. 'Complaint' (Urgency: High)
    2. 'General Enquiry' (Urgency: Low)
    3. 'Service Request' (Urgency: Medium)
    
    Request: "{request_text}"
    
    Return ONLY a JSON object in this exact format: {{"type": "category", "urgency": "level"}}
    """
    
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a precise data extraction assistant. You must respond in valid JSON only."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model="llama-3.1-8b-instant", # Alternatively: "llama3-70b-8192"
            temperature=0.1,        # Low temperature for deterministic output
            response_format={"type": "json_object"} # Forces Llama to output valid JSON
        )
        
        # Extract and parse the JSON response
        result_text = chat_completion.choices[0].message.content
        return json.loads(result_text)
        
    except Exception as e:
        print(f"Classification Error: {e}")
        # Fallback safeguard to prevent pipeline crashes
        return {"type": "General Enquiry", "urgency": "Low"}


def generate_ai_response(prompt_instruction: str) -> str:
    """Generates a tailored text response using Groq/Llama."""
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful and professional customer support agent."
                },
                {
                    "role": "user",
                    "content": prompt_instruction
                }
            ],
            model="llama-3.1-8b-instant",
            temperature=0.7,
        )
        return chat_completion.choices[0].message.content
        
    except Exception as e:
        print(f"Generation Error: {e}")
        return "We have received your message and will get back to you shortly."