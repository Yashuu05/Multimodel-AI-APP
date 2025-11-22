import os
from elevenlabs import ElevenLabs, Voice, VoiceSettings

# function to convert text intto speech
def text_to_speech(text, voice_id='nPczCjzI2devNBz1zQrb'):

    """
    This function is responsible to convert the AI generated response into Audio 
    using voices from the elevenlabs.
    """
    
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise Exception("Elevenlabs API key is missing.")
    client = ElevenLabs(api_key=api_key)

    audio = client.text_to_speech.convert(
        voice_id=voice_id,
        model_id='eleven_multilingual_v2',
        text=text,
        voice_settings=VoiceSettings(
            stability=0.5,
            similarity_boost=0.8,
        ),
        output_format='mp3_44100_128'
    )

    audio_bytes = b"".join(audio)
    return audio_bytes

