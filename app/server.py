import base64
import json
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os

# import your worker functions
from worker import speech_to_text, text_to_speech, openrouter_process_message

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/speech-to-text', methods=['POST'])
def speech_to_text_route():
    """
    Receives audio from frontend, sends to Watson STT, returns transcribed text.
    """
    try:
        audio_binary = request.data
        text = speech_to_text(audio_binary)
        return jsonify({"text": text}), 200
    except Exception as e:
        print("Error in speech_to_text_route:", e)
        return jsonify({"error": str(e)}), 500

@app.route('/process-message', methods=['POST'])
def process_message_route():
    """
    Handles text input from the frontend, sends to OpenRouter (DeepSeek), and returns the model’s response.
    """
    try:
        data = request.get_json()
        user_message = data.get("userMessage", "")
        voice = data.get("voice", "default")

        print(f"User message received: {user_message}")

        # Call your OpenRouter helper
        model_response = openrouter_process_message(user_message)
        print("Model response:", model_response)

        # (Later we’ll add text_to_speech to make this spoken)
        response_data = {
            "openaiResponseText": model_response,
            "openaiResponseSpeech": None
        }

        return jsonify(response_data), 200

    except Exception as e:
        print("Error in process_message_route:", e)
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(port=8000, host='0.0.0.0', debug=True)
