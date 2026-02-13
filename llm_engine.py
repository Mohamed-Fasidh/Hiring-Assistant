import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"  

def generate_llm_response(messages_or_prompt):

    # Convert chat messages into a single prompt
    if isinstance(messages_or_prompt, list):
        prompt = ""
        for msg in messages_or_prompt:
            prompt += f"{msg['role'].upper()}: {msg['content']}\n"
    else:
        prompt = messages_or_prompt

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_predict": 800,    
            "temperature": 0.7
        }
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    return response.json()["response"]
