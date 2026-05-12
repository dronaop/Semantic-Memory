from common import collection
from inference.inference import embedding_model as model

def get_memories(messages, userid, conversation_id, n=6):
    
    text = "\n".join(m for m in messages)
    chunks = []
    current = ''
    seen = {}
    for line in text.split('\n'):
        if not line.strip():
            continue
        current += " " +line
        if len(current) >1000:
            chunks.append(current)
            current= line
    if current and current!= line:
        chunks.append(current)    
    if not chunks:
        return []
    
    for chunk in chunks:
        embedding = model.encode([chunk]).tolist()        
        results = collection.query(
            query_embeddings=embedding,
            n_results=min(n, collection.count()), 
            where={
                "$and": [
                    {"userid": {"$eq": userid}},
                    {"conversation_id": {"$eq": conversation_id}}
                ]
            },
            include=["documents", "metadatas", "distances"]
        )

    
    for mem_id, doc, meta, dist in zip(
        results["ids"][0],
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0] 
    ):
        if mem_id not in seen or dist < seen[mem_id]['distances']:
            seen[mem_id] = {
                "id": mem_id,
                "content": doc,
                "is_pinned": meta.get("is_pinned", False),
                "memory_type": meta.get("memory_type", "auto"),
                "distances": dist
            }
    return sorted(seen.values(), key=lambda x: x["distance"])