from retrival.retrieve import get_memories
from Pipeline.pipeline import process_memories
from common.utils import base, endpoint
from message_builder.chat import Chat  
from rich import print


speaker_name = input("Character name:")
speaker_context = input("Persona:")

chat = Chat(base, endpoint, speaker_name, speaker_context)

messages = []
userid = 1
conversation_id = 101
 
CHUNK_SIZE = 4   
turn_count = 0
 
while True:
    user_input = input("You: ")
    if user_input.lower() == "break":
        break
 

    memories = get_memories(user_input, userid, conversation_id)
    memory_texts = [mem["content"] for mem in memories] if memories else []

    messages.append({"role": "user", "content": user_input})
    reply = chat.send(memory_texts, messages[-8:])
    messages.append({"role": "assistant", "content": reply})
 
    print(f"Bot: {reply}")
    print(f"Memories used: {[mem['content'] for mem in memories]}")

 
    turn_count += 1
 
    
    if turn_count % CHUNK_SIZE == 0:
        chunk = messages[-(CHUNK_SIZE):]  
        process_memories(chunk, userid, conversation_id, memories)
 