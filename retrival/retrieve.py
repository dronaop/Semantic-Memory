from common import embedding_model as model, collection

def get_memories(query, userid, conversation_id, n=6):
    embedding = model.encode([query]).tolist()
    
    existing = collection.get(
        where={
            "$and": [
                {"userid": {"$eq": userid}},
                {"conversation_id": {"$eq": conversation_id}}
            ]
        },
        include=[]
    )
    count = len(existing["ids"])
    
    if count == 0:
        return []

    results = collection.query(
        query_embeddings=embedding,
        n_results=min(n, count), 
        where={
            "$and": [
                {"userid": {"$eq": userid}},
                {"conversation_id": {"$eq": conversation_id}}
            ]
        },
        include=["documents", "metadatas", "distances"]
    )

    memories = []
    for mem_id, doc, meta in zip(
        results["ids"][0],
        results["documents"][0],
        results["metadatas"][0]
    ):
        memories.append({
            "id": mem_id,
            "content": doc,
            "is_pinned": meta.get("is_pinned", False),
            "memory_type": meta.get("memory_type", "auto"),
        })
    return memories