from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image
import io

load_dotenv()

client = genai.Client()

# Chat instance registry
chat_sessions = {}

# generate text
def stream_gemini_response(prompt, session_id="main_session", temp=0.7, system_prompt='You are a helpful assistant', model="gemini-2.5-flash"):
    
    """
    text to text
    Generates response in text. 
    """
    # Use a single session for multi-turn chats (persistent history)
    if session_id not in chat_sessions:
        chat_sessions[session_id] = client.chats.create(
            model=model,
            config=types.GenerateContentConfig(
                temperature=temp,
                system_instruction=system_prompt
                )
            )

    chat = chat_sessions[session_id]

    # Send prompt & stream response
    response_stream = chat.send_message_stream(prompt)
    
    full_response = ""
    for chunk in response_stream:
        text = chunk.text or ""
        full_response += text
        yield text

# -------------------------------------------------------------------------------------------------------------------------------------------
def reset_gemini_session(session_id="main_session"):
    if session_id in chat_sessions:
        del chat_sessions[session_id]

# image understanding -----------------------------------------------------------------------------------------------------------------------
def stream_gemini_image(prompt, image_uploaded, session_id='main_session',
                        system_prompt='You are a helpful assistant', model='gemini-2.5-flash',
                        mime_type=None):
    
    """
    image to text
    
    This function is responsible for analyzing Image and generates text response.
    It accepts image file and returns text response.
    Only vision capable LLMs are able to analyze the image. If non-vision LLM is used, it will fail to analyze 
    the Image.
    """

    if session_id not in chat_sessions:
        chat_sessions[session_id] = client.chats.create(
            model=model,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt
            )
        )
    chat = chat_sessions[session_id]

    # If image_uploaded is a stream/buffer (BytesIO), read bytes from it
    image_data = image_uploaded.read()

    # Determine mime_type: prefer explicit arg, else try attribute on upload
    if mime_type is None:
        mime_type = getattr(image_uploaded, "type", None)
        # fallback to jpeg if unknown
        if mime_type is None:
            mime_type = "image/jpeg"

    response_stream = chat.send_message_stream(
        [
            # pass text as keyword
            types.Part.from_text(text=prompt),
            # pass bytes with keywords
            types.Part.from_bytes(data=image_data, mime_type=mime_type)
        ]
    )

    full_response = ""
    for chunk in response_stream:
        text = getattr(chunk, "text", "") or ""
        full_response += text
        yield text


# resizing image -------------------------------------------------------------------------------------------------------------------------
def resize_uploaded_image(image_uploaded, max_size=(512, 512)):

    """
    Resizes the image provided my the user.
    """
    img = Image.open(image_uploaded)

    img.thumbnail(max_size)

    buffer = io.BytesIO()
    img.save(buffer, format=img.format)
    buffer.seek(0)

    return buffer