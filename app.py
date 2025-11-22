from gemini_engine import stream_gemini_response, stream_gemini_image, resize_uploaded_image
import streamlit as st
from chat_engine import stream_response, stream_response_image
import random
from tts_engine import text_to_speech
from audio_egine import generate_audio

st.set_page_config(
    layout='wide',
    initial_sidebar_state='expanded',
    page_title='Custom LLM'
)

# function to print random welcome message
@st.cache_resource
def welcomeMessage():
    # title
    st.title("Streamlit Bot - your daily AI friend.")

    # welcome message list
    welcome_message = [
        "Hello!",
        "Welcome friend!",
        "Let's have a chat",
    ]
    # display welcome message to user
    st.subheader(f'{random.choice(welcome_message)}')

# display welcome message
welcomeMessage()
# sidebar
st.sidebar.title('⚙️ Settings')
# radio
provider = st.radio('select Provider', ['Local (ollama)', 'Cloud (Gemini)'])
# provider conditions
if provider == 'Local (ollama)':
    # select model
    model_choice = st.sidebar.selectbox('select model', ['gemma3:1b','llama3.2:1b','llava:latest'], index=0)
    image_choice = st.sidebar.radio("Image Capability (Undertsands image, does not generates.)", ['ON','OFF'], index=1)
    if image_choice == 'ON':
        uploaded_file = st.file_uploader("Upload an Image", type=['png','jpg','jpeg'])
    else:
        pass
    
    # clear button
    if st.sidebar.button("🗑️  Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

elif provider == 'Cloud (Gemini)':
    # select model
    model_choice = st.sidebar.selectbox('select model', ['gemini-2.0-flash', 'gemini-2.5-flash-lite', 'gemini-2.5-flash', 'gemini-2.5-pro'])
    image_choice = st.sidebar.radio("Image Capability (Undertsands image, does not generates.)", ['ON','OFF'], index=1)
    if image_choice == 'ON':
        uploaded_file = st.file_uploader("Upload an Image", type=['png','jpg','jpeg'])
    else:
        pass
    audio_choice = st.sidebar.selectbox('Analyze Audio', ['Yes','No'], index=1)
    if audio_choice == 'Yes':
        audio_file_uploaded = st.file_uploader("upload Audio File", type=['mp3'])
    else:
        audio_file_uploaded = None
    with st.sidebar.form("⚙️ Settings"):
        temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)
        system_prompt = st.text_area("System Prompt", placeholder='you are a helpful assistant')
        apply_button = st.form_submit_button("Apply")

    # clear button
    if st.sidebar.button("🗑️  Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

if provider == 'Cloud (Gemini)' or provider == 'Local (ollama)':
    tts_enable=st.sidebar.selectbox("Enable Voice Output (TTS)", ['Yes','No'], index=1)
    if tts_enable == 'Yes':
        selected_voice = st.sidebar.selectbox("Select Voice", ['Jessica','Brian','Will'])



# display name of current model
#st.info(f"you are currently using **{model_choice}** LLM.")   

# Chat history storage
if "messages" not in st.session_state:
    st.session_state.messages = []

#  Display previous messages (if any)
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# user input
user_input = st.chat_input('type your thoughts here', width='stretch')

# USER ENTERED MESSAGE
if user_input:
    
    # Store and display user message
    st.session_state.messages.append({'role':'user', 'content': user_input})
    with st.chat_message('user'):
        st.write(user_input)

    try:

        # case 1 - Audio analyze
        if provider == 'Cloud (Gemini)' and audio_choice == 'Yes' and audio_file_uploaded:
            if model_choice != 'gemini-2.5-pro':
                st.warning("Pleasae use model with audio understanding.")
            else:
                st.audio(audio_file_uploaded, format='audio/mp3')
                #audio_file_uploaded.seek(0)

                with st.chat_message('assistant'):
                    with st.spinner("tninking---"):
                        result_box = st.empty()
                        collected = ''

                        for chunk in generate_audio(prompt=user_input, audio_file_uploaded=audio_file_uploaded, system_prompt=system_prompt, temp=temperature, model=model_choice):
                            collected += chunk
                            result_box.write(collected)
                st.session_state.messages.append({"role": "assistant", "content": collected})

        # CASE 2 — IMAGE + TEXT → Vision Response Only
        elif image_choice == 'ON' and uploaded_file:
            
            resized_image = resize_uploaded_image(uploaded_file, max_size=(512,512))
            st.image(resized_image, caption='Resized image preview', width=250)

            with st.chat_message('assistant'):
                with st.spinner("Thinking..."):
                    response_holder = st.empty()
                    partial_output = ""

                    if provider == 'Cloud (Gemini)':
                        for chunk in stream_gemini_image(
                            prompt=user_input,
                            image_uploaded=resized_image,
                            system_prompt=system_prompt
                        ):
                            partial_output += chunk
                            response_holder.write(partial_output)

                    elif provider == 'Local (ollama)':
                        if model_choice != 'llava:latest':
                            st.warning("Please select vision capable model. (llava)")
                        else:
                            for chunk in stream_response_image(
                                prompt=user_input,
                                image_uploaded=resized_image,
                                model=model_choice
                            ):
                                partial_output += chunk
                                response_holder.write(partial_output)

            st.session_state.messages.append({'role':'assistant', 'content': partial_output})

        # CASE 3 — TEXT ONLY → Normal Text Response
        else:
            with st.chat_message('assistant'):
                with st.spinner("Thinking..."):
                    response_holder = st.empty()
                    partial_output = ""

                    if provider == 'Local (ollama)':
                        for chunk in stream_response(user_input, model=model_choice):
                            partial_output += chunk
                            response_holder.write(partial_output)

                    elif provider == 'Cloud (Gemini)':
                        for chunk in stream_gemini_response(
                            user_input,
                            temp=temperature,
                            system_prompt=system_prompt,
                            model=model_choice
                        ):
                            partial_output += chunk
                            response_holder.write(partial_output)
            
            st.session_state.messages.append({'role':'assistant', 'content': partial_output})
            # Audio mode is ON
            if tts_enable == 'Yes':
                try:
                    if selected_voice == 'Jessica':
                        selected_voice_id = 'cgSgspJ2msm6clMCkdW9'
                    elif selected_voice == 'Brian':
                        selected_voice_id = 'nPczCjzI2devNBz1zQrb'
                    elif selected_voice == 'Will':
                        selected_voice_id = 'bIHbv24MWmeRgasZH58o'
                    with st.spinner("Loading audio..."):
                        audio_data = text_to_speech(text=partial_output, voice_id=selected_voice_id)
                        st.audio(audio_data, format='audio/mp3')
                except Exception as e:
                    st.error(f"Error! {e}")

    except Exception as e:
        st.error(f"Error! {e}")
else:
    st.warning("Oops! you haven't entered prompt.")