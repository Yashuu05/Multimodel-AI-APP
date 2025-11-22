from google import genai
from google.genai import types

def generate_audio(prompt, audio_file_uploaded, system_prompt='you are helpful assistant', temp=0.6, model='gemini-2.5-pro'):
    
    """
    Audio to text

    The LLM analyzes the provided audio file by user and returns its response in text. 
    It never generates Audio.
    Use LLMs which are capable of accepting Audio input.
    """

    audio_byte = audio_file_uploaded.read()
    client = genai.Client()
    response = client.models.generate_content_stream(
        model=model,
        contents=[
            prompt,
            types.Part.from_bytes(
                data=audio_byte,
                mime_type='audio/mp3',
            )
        ],
        config=types.GenerateContentConfig(
        temperature=temp,
        system_instruction=system_prompt
    )
    )

    for chunk in response:
        if hasattr(chunk, "text") and chunk.text:
            yield chunk.text
    