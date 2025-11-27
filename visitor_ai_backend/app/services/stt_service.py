class STTService:
    def __init__(self, provider: str = "local"):
        self.provider = provider

    def transcribe(self, audio_base64: str) -> str:
        # placeholder: decode/process audio and return a transcript
        # In production, integrate with an actual STT provider
        return "[transcribed audio placeholder]"
