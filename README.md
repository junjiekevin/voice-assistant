# AI Voice Assistant (Flask + OpenRouter + IBM Watson)

A full-stack **AI Voice Assistant** built with Python, Flask, and JavaScript — originally based on IBM’s *“Chat App with Voice and OpenAI”* guided project.  
This version was adapted to run **locally** while keeping the original **IBM Watson Speech-to-Text (STT)** and **Text-to-Speech (TTS)** integrations intact for educational purposes.

## Overview

This app:
- Accepts text or voice input  
- Processes it with **DeepSeek Chat (via OpenRouter)**  
- Returns a smart, contextual response  
- Includes full IBM Watson STT/TTS integration (cloud-only)  

The **IBM endpoints** used in the original lab (`sn-watson-stt` and `sn-watson-tts`) only work inside IBM’s Skills Network cloud.  
They’re preserved here to demonstrate real-world API integration, even though they can’t be called locally.

## Stack

**Backend:** Flask (Python)  
**Frontend:** HTML, CSS (Bootstrap), JavaScript  
**AI Model:** DeepSeek v3.1 (via [OpenRouter](https://openrouter.ai))  
**Cloud APIs:** IBM Watson STT / TTS *(for reference only)*  

## Run Locally

### Clone the repository
```bash
git clone https://github.com/<your-username>/voice-assistant.git
cd voice-assistant/app
```

### Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # (Windows)
# or
source venv/bin/activate     # (Mac/Linux)
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Create a `.env` file
```bash
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### Run the Flask app
```bash
python server.py
```

Visit → [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Notes

- **OpenRouter integration (DeepSeek)** works locally — provides real AI chat responses.  
- **IBM Speech-to-Text** and **Text-to-Speech** are included but cloud-locked *(Skills Network only)*.  
- They remain for demonstration and portfolio purposes, showcasing RESTful API structure and error handling.

## IBM Cloud Endpoint Note

Both IBM Watson APIs used in this project (`sn-watson-stt` and `sn-watson-tts`) are **only available inside IBM’s Skills Network Cloud**.  
They are kept in the code for educational purposes — to show proper API request formatting, headers, and data handling — but will not execute outside IBM’s environment.

If you want to make the project fully operational locally, you can replace those endpoints with:
- **OpenAI Whisper API** (for STT)
- **Google Text-to-Speech (gTTS)** or **Hugging Face Bark** (for TTS)

## Key Learning Outcomes

By completing this project, you gain hands-on experience in:
- Building RESTful APIs with Flask  
- Integrating external AI services (OpenAI, IBM Watson, OpenRouter)  
- Handling JSON, binary, and environment variables securely  
- Designing modular backend logic  
- Creating responsive frontends with HTML/CSS/JS  

## Credits

- **Original Template:** [IBM Skills Network – Chat App with Voice and OpenAI](https://github.com/ibm-developer-skills-network/bkrva-chatapp-with-voice-and-openai-outline)  
- **Adapted & Extended By:** Kevin Lee  
- **AI Model:** DeepSeek v3.1 (via OpenRouter)