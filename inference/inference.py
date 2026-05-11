from common import SentenceTransformer, requests,load_dotenv, os, url



embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

def call_groq(message, temperature=0.2, json_mode=False):
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": message,
        "temperature": temperature,
    }
    print(message)
    if json_mode:
        payload["response_format"] = {"type": "json_object"}
 
    headers = {"Authorization": f"Bearer {os.getenv("api_key")}"}
    response = requests.post(url=url, json=payload, headers=headers)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()
 
