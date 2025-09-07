from transformers import pipeline

def transcribe_audio(file_path):
    transcriber = pipeline("automatic-speech-recognition", model="openai/whisper-base")
    result = transcriber(file_path)
    return result["text"]
