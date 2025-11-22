# 🎙️ Multimodal AI Chat Assistant  
A fully interactive AI-powered web application built using **Streamlit**, **Ollama (local LLM)**, **Google Gemini (cloud LLM)**, and **ElevenLabs TTS**.  
This app supports **text, images, and audio inputs** with streaming responses and voice output.

---

_Note_ : 
- _To use and implement Local Models, please ensure you have `Ollama` **installed** and **running** in your machine. Download necessary **LLMs** from Ollama. Download Ollama from [https://ollama.com/download]_
- _To use and run Gemini LLMs, ensure you have free `API` key. Get Your Free API key from [https://aistudio.google.com/api-keys]_

---

## 🚀 Features

### 🧠 1. Multi-Model Support
- **Local LLM (Ollama)** – Run Gemma 3 or any supported local model offline.
- **Cloud LLM (Google Gemini 2.5)** – Use multimodal vision/audio capabilities.

### 💬 2. Streaming Chat Interface
- Real-time responses using `st.chat_message` and `st.write_stream`.
- Full message history and context retention. 
- System prompts and temperature tuning.
- _`Note: Ollama LLMs does not support context retention (does not remebers past conversations).`_
- _`While Gemini LLMs supports all of the above`_

### 🖼️ 3. Vision Support
- Upload images (JPG/PNG/WebP)
- Ask the AI to analyze, summarize, describe, or extract details.
- _Note : Ensure to use only vision capable LLMs to analyze Images, otherwise LLM will fail to analyze image._
- _Use `gemini-2.5-pro` (in Cloud) or `llava:latest` (in Local) for image input_.

### 🎧 4. Audio Support
- Upload `.mp3` files
- Gemini analyzes speech, sounds, tone, transcription, and more.

### 🔊 5. Voice Output (TTS)
- Generate lifelike speech using **ElevenLabs Text-to-Speech** API.
- Play AI-generated audio inside chat.

### 🎛️ 6. Customizable UI
- Clean Streamlit interface
- Sidebar with model selector, temperature, and system instructions
- _Note_ : _only supported by Gemini LLMs only. It is not supported by Ollama models_.

---

## 📂 Project Structure

```
.
├── app.py                     # Main Streamlit app
├── audio_engine.py            # Backend for audio processing
├── tts_engine.py              # ElevenLabs Text-to-Speech
├── requirements.txt           # Dependencies
├── README.md                  # Documentation
├── chat_engine.py             # Local LLM response generation
├── gemini_engine.py           # Gemini LLM response and Image analyzing
└── .gitignore                 # Ignore sensitive and unnecessary files
```

---

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Yashuu05/Multimodel-AI-APP.git
cd Multimodel-AI-APP
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install Requirements
```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```
GEMINI_API_KEY=your_gemini_api_key_here
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
```

> **Never push your `.env` to GitHub.**  

---

## ▶️ Running the App

```bash
streamlit run app.py
```

The app will open in your browser at:

```
http://localhost:8501
```

---

## 🧪 Supported Inputs & Examples

### **Text Input**
Ask questions, generate content, analyze data.

### **Image Input**
- “Describe this image.”
- “Extract text from this photo.”
- “Identify objects.”

### **Audio Input**
- “What is being said in this audio clip?”
- “Summarize the conversation.”
- “Identify background noises.”

---

## 🧩 Tech Stack
```

| Component            | Technology Used                      |
|----------------------|--------------------------------------|
| Frontend UI          | Streamlit                            |
| Local LLM Backend    | Ollama (Gemma 3, etc.)               |
| Cloud LLM Backend    | Google Gemini Models                 |
| TTS                  | ElevenLabs                           |
| Audio / Image Parsing| Gemini Multimodal API                |
| Session Handling     | Streamlit Session State              |

```

---

## 🌟 Future Enhancements
- Live microphone recording
- Continuous voice conversation mode
- LangChain memory integration
- Chat history export (PDF/JSON)

---

## 📄 License
This project is open-source and free to use.

---

## 🙌 Acknowledgments
- Google Gemini team  
- Ollama community  
- ElevenLabs API  
- Streamlit for the interactive UI  

---
## Resources
- Ollama Docs : [https://docs.ollama.com/]
- Ollama : [https://ollama.com/search]
- Streamlit : [https://docs.streamlit.io/]
- Gemini API Docs: [https://ai.google.dev/gemini-api/docs/quickstart]
- Google AI Studio : [https://aistudio.google.com/]

---
## 🔥 Author
**Yash** – Computer Engineering Student  
- Passionate about AI, ML, and building real-world software that actually *works*.  
