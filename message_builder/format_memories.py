def _format_memories_for_prompt(memories):
    if not memories:
        return " No existing memories yet", {}
    
    short_id_map = {}
    lines = []
    for i, mem in enumerate(memories):
        short_id = str(i+1)
        short_id_map[short_id] = mem["id"]

        fixed = "(FIXED MEMORY, DO NOT TOUCH)"\
            if mem["memory_type"] == "user" or mem["is_pinned"] else ""
        lines.append(f"[id:{short_id}]{fixed} {mem['content']}")
    return "\n".join(lines), short_id_map  