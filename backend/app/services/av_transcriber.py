from typing import Optional


def transcribe_audio_video(path: str) -> str:
    # First, try SpeechRecognition for simple audio
    try:
        import speech_recognition as sr
        r = sr.Recognizer()
        with sr.AudioFile(path) as source:
            audio = r.record(source)
        return r.recognize_google(audio)
    except Exception:
        pass

    # Fallback to Whisper if available
    try:
        import whisper
        model = whisper.load_model("base")
        result = model.transcribe(path)
        return result.get("text", "")
    except Exception:
        return ""


