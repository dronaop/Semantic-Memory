from common import Environment, FileSystemLoader, _parse_actions
from inference.inference import call_groq
from message_builder.format_memories import _format_memories_for_prompt
from operations import _do_update, _do_delete, _do_add
from rich import print

def process_memories(messages_chunk, userid, conversation_id, existing_memories):

    print(f"\n--- Running agentic memory on {len(messages_chunk)} messages ---")
    env = Environment(loader=FileSystemLoader("/home/deepanshu/Desktop/semantic_rag/template"))
    MEMORY_SYSTEM_PROMPT = env.get_template('cud.jinja').render()
   
    existing = existing_memories or []
    past_memories_text, short_id_map = _format_memories_for_prompt(existing)
 
   
    chat_text = "\n".join(
        f"{'User' if m['role'] == 'user' else 'Bot'}: {m['content']}" for m in messages_chunk
    )
    
#------------------------------------------------------------------
    user_message = (
        f"## Recent Conversation\n{chat_text}\n\n"
        f"## Existing Story Memories\n{past_memories_text}"
    )
    raw = call_groq(
    message=[
        {"role": "system", "content": MEMORY_SYSTEM_PROMPT},
        {"role": "user",   "content": user_message},
    ],
    temperature=0.2,
    json_mode=True
)
    print("raw", raw)
#------------------------------------------------------------------

    actions = _parse_actions(raw)
    if not actions:
        print("No actions. Memory unchanged.")
        return
 
    print(f"Executing {len(actions)} actions...")
    for action in actions:
        op = action.get("operation", "").lower()
        short_id = action.get("memory_id", "")
        content = action.get("memory", {}).get("content", "")
 
        if op == "add":
            if not content:
                print("  [WARN] add missing content, skipping")
                continue
            _do_add(content, userid, conversation_id)
 
        elif op == "update":
            real_id = short_id_map.get(short_id)
            if not real_id or not content:
                print(f"  [WARN] update bad memory_id '{short_id}' or missing content")
                continue
            _do_update(real_id, content, existing)
 
        elif op == "delete":
            real_id = short_id_map.get(str(short_id))
            if not real_id:
                print(f"  [WARN] delete bad memory_id '{short_id}'")
                continue
            _do_delete(real_id, existing)
 
        else:
            print(f"  [WARN] unknown op '{op}', skipping")
 