import os

from dotenv import load_dotenv
from openai import OpenAI

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

load_dotenv()
WHISPER_MODEL = "whisper-1"


def apply_whisper(filepath: str, mode: str) -> str:

    if mode not in ("translate", "transcribe"):
        raise ValueError(f"Invalid mode: {mode}")

    prompt = "Hello, this is a properly structured message. GPT, ChatGPT."

    with open(filepath, "rb") as audio_file:
        if mode == "translate":
            response = client.audio.translations.create(model=WHISPER_MODEL, file=audio_file, prompt=prompt)
        elif mode == "transcribe":
            response = client.audio.transcriptions.create(model=WHISPER_MODEL, file=audio_file, prompt=prompt)

    transcript = response.text
    return transcript

