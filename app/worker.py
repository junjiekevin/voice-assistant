import base64
import requests
import os
from dotenv import load_dotenv

load_dotenv()

def speech_to_text(audio_binary):
    """
    Converts raw audio data to text using IBM Watson Speech-to-Text API.

    NOTE:
        This function is written exactly as it would run inside IBM's
        Skills Network cloud environment. The endpoint used below
        (https://sn-watson-stt.labs.skills.network) is only accessible
        from within IBM’s hosted environment and will not work locally.

        It is included here for educational and portfolio purposes to
        demonstrate how to properly implement a real Speech-to-Text
        API integration.

    Parameters:
        audio_binary (bytes): The raw binary audio data (e.g., from
                              a recorded WAV file or microphone).

    Returns:
        str: Transcribed text from the audio if successful, or an
             empty string if the request fails.
    """
    base_url = "https://sn-watson-stt.labs.skills.network"
    api_url = base_url + "/speech-to-text/api/v1/recognize"

    params = {"model": "en-US_Multimedia"}

    try:
        # Send audio to IBM Watson Speech-to-Text
        response = requests.post(api_url, params=params, data=audio_binary)
        response.raise_for_status()
        result = response.json()

        # Extract the transcript text
        if result.get("results"):
            text = result["results"][0]["alternatives"][0]["transcript"]
            print("Recognized text:", text)
            return text
        else:
            return ""
    except Exception as e:
        print("Error in speech_to_text:", e)
        return ""

def text_to_speech(text, voice=""):
    """
    Converts text to spoken audio using IBM Watson Text-to-Speech API.

    NOTE:
        This function is fully implemented to match the structure of
        IBM's Skills Network cloud setup. The endpoint used below
        (https://sn-watson-tts.labs.skills.network) is only accessible
        from within IBM’s hosted environment, not on local machines.

        It is kept in this repository for demonstration and learning
        purposes to show how a real TTS service integration works.

    Parameters:
        text (str): The text input to convert into speech.
        voice (str): Optional. A specific voice model (e.g.,
                     'en-US_AllisonV3Voice').

    Returns:
        bytes: The synthesized speech audio (in WAV format) if successful.
    """
    base_url = "https://sn-watson-tts.labs.skills.network"
    api_url = base_url + "/text-to-speech/api/v1/synthesize?output=output_text.wav"

    # Add voice parameter if specified
    if voice != "" and voice != "default":
        api_url += "&voice=" + voice

    headers = {
        "Accept": "audio/wav",
        "Content-Type": "application/json",
    }

    json_data = {"text": text}

    try:
        # Send the text to IBM Watson Text-to-Speech
        response = requests.post(api_url, headers=headers, json=json_data)
        response.raise_for_status()

        print("Text-to-Speech request successful.")
        return response.content

    except Exception as e:
        print("Error in text_to_speech:", e)
        return b""

def openrouter_process_message(user_message):
    """
    Sends the user's message to DeepSeek via OpenRouter and returns the response text.
    """
    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        return "Error: OPENROUTER_API_KEY not found in environment variables."

    headers = {
        "Authorization": f"Bearer {api_key}",
        "HTTP-Referer": "http://localhost:8080",  # recommended per OpenRouter docs
        "X-Title": "Voice Assistant Demo",
        "Content-Type": "application/json"
    }

    data = {
        "model": "deepseek/deepseek-chat-v3.1:free",
        "messages": [
            {"role": "system", "content": "You are a friendly, helpful personal assistant."},
            {"role": "user", "content": user_message}
        ],
        "temperature": 0.7,
        "max_tokens": 512
    }

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=data,
            timeout=60
        )
        response.raise_for_status()
        result = response.json()
        reply = result["choices"][0]["message"]["content"].strip()
        return reply

    except Exception as e:
        print("Error contacting OpenRouter:", e)
        return "Sorry, I couldn’t reach the language model service right now."
