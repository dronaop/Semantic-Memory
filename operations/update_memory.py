from common import collection, datetime
from inference.inference import embedding_model as model

def _do_update(memory_id, new_content, existing_memories):
    
    old = next((m for m in existing_memories if m["id"] == memory_id), None)
    if not old:
        print(f"  [UPDATE] id {memory_id[:8]} not found, skipping")
        return
    print(old)

    if old["memory_type"] == "user" or old["is_pinned"]:
        print(f"  [UPDATE] BLOCKED — memory {memory_id[:8]} is protected")
        return
 
    new_embedding = model.encode([new_content]).tolist()
    collection.update(
        ids=[memory_id],
        documents=[new_content],
        embeddings=new_embedding,
        metadatas=[{
            "userid": old.get("userid", ""),       
            "conversation_id": old.get("conversation_id", ""),
            "is_pinned": old["is_pinned"],
            "memory_type": old["memory_type"],
            "created_at": old.get("created_at", datetime.now().isoformat()),
            "past_content": old["content"],         
        }]
    )
    print(f"  [UPDATE] '{old['content'][:50]}' → '{new_content[:50]}'")
 