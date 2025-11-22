# App backend
from ollama import Client
from ollama import chat
client = Client()

# text to text
def stream_response(prompt, model="gemma3:1b"):

    # latest user message
    messages = [{"role": "user", "content": prompt}]
    
    for part in client.chat(model, messages=messages, stream=True):
        yield part['message']['content']  

# image to text
def stream_response_image(prompt, image_uploaded, model='llava:latest'):

    messages = []
    img = image_uploaded.read()

    messages.append({
        'role':'user',
        'content':prompt,
        'images':[img]
        }
    )
        # Stream response
    for part in client.chat(model=model, messages=messages, stream=True):
         yield part["message"]["content"]
