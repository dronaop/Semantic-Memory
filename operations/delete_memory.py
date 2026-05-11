from common import collection


def _do_delete(memory_id, existing_memories):
    old = next((m for m in existing_memories if m["id"] == memory_id), None)
    if not old:
        print(f"  [DELETE] id {memory_id[:8]} not found, skipping")
        return
 
    if old["memory_type"] == "user" or old["is_pinned"]:
        print(f"  [DELETE] BLOCKED — memory {memory_id[:8]} is protected")
        return
 
    collection.delete(ids=[memory_id])
    print(f"  [DELETE] '{old['content'][:70]}'")