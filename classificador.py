from ollama import chat
from ollama import ChatResponse

response: ChatResponse = chat(model='qwen2.5:1.5b', messages=[
  {
    'role': 'user',
    'content': 'oi',
  },
])
print(response['message']['content'])
# or access fields directly from the response object
print(response.message.content)