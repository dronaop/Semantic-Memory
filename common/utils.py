from .imports import chromadb, json, re


base = "https://api.groq.com/openai"
endpoint = "/v1/chat/completions"
url = base + endpoint

client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name = "memories")

def _parse_actions(raw):
    def extract(text):
        return json.loads(text).get("actions", [])
 
    try:
        return extract(raw)
    except json.JSONDecodeError:
        pass
 
    try:
        start = raw.index("{")
        end = raw.rindex("}") + 1
        return extract(raw[start:end])
    except (ValueError, json.JSONDecodeError):
        pass
    try:
        match = re.search(r"```(?:json)?\s*(.*?)```", raw, re.DOTALL)
        if match:
            return extract(match.group(1).strip())
    except (json.JSONDecodeError, AttributeError):
        pass
 
    print("[WARN] Could not parse LLM response — no actions taken")
    return []