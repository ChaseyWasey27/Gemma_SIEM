from ollama import chat

response = chat(
    model="gemma3:12B", 
    messages = [{"role": "user", "content": "Say hello and confirm you are working."}],)
print(response.message.content)