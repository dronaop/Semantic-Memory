from common import collection, uuid, datetime
from inference.inference import embedding_model as model

def _do_add(content, userid, conversation_id):
    embedding = model.encode([content]).tolist()
    collection.add(
        ids=[str(uuid.uuid4())],
        documents=[content],
        embeddings=embedding,
        metadatas=[{
            "userid": userid,
            "conversation_id": conversation_id,
            "is_pinned": False,
            "memory_type": "auto",          
            "created_at": datetime.now().isoformat(),
        }]
    )
    print(f"  [ADD] '{content}'")