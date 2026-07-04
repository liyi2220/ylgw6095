import asyncio
import json
from typing import Optional

class VoiceEngine:
    """贾维斯语音引擎 — TTS + STT 封装"""
    
    def __init__(self, config_path: str = "jarvis/config/settings.json") -> None:
        with open(config_path, "r", encoding="utf-8") as f:
            self.config = json.load(f)
        self.voice_config = self.config["voice"]
        self.tts_engine = self.voice_config["engine"]
        self.language = self.voice_config["language"]
    
    async def text_to_speech(self, text: str, output_path: Optional[str] = None) -> str:
        """文本转语音"""
        if self.tts_engine == "edge-tts":
            return await self._edge_tts(text, output_path)
        else:
            return self._pyttsx3_tts(text)
    
    async def _edge_tts(self, text: str, output_path: Optional[str]) -> str:
        """使用 edge-tts 生成高质量语音"""
        try:
            import edge_tts
            voice = "zh-CN-YunxiNeural" if self.language == "zh-CN" else "en-US-GuyNeural"
            out = output_path or "jarvis/audio/output.mp3"
            communicate = edge_tts.Communicate(text, voice)
            await communicate.save(out)
            return f"[TTS] Audio saved: {out}"
        except ImportError:
            return "[TTS] edge-tts not installed. Run: pip install edge-tts"
    
    def _pyttsx3_tts(self, text: str) -> str:
        """使用 pyttsx3 本地语音合成"""
        try:
            import pyttsx3
            engine = pyttsx3.init()
            engine.setProperty("rate", self.voice_config["rate"])
            engine.setProperty("pitch", self.voice_config["pitch"])
            engine.say(text)
            engine.runAndWait()
            return "[TTS] Spoken via pyttsx3"
        except ImportError:
            return "[TTS] pyttsx3 not installed. Run: pip install pyttsx3"
    
    async def speech_to_text(self, audio_path: str) -> str:
        """语音转文本"""
        try:
            import whisper
            model = whisper.load_model("base")
            result = model.transcribe(audio_path, language=self.language[:2])
            return result["text"]
        except ImportError:
            return "[STT] whisper not installed. Run: pip install openai-whisper"


def main():
    import asyncio
    engine = VoiceEngine()
    print("=" * 60)
    print("J.A.R.V.I.S. Voice Engine v1.0")
    print("=" * 60)
    print("TTS Engine:", engine.tts_engine)
    print("Language:", engine.language)
    print("\n[Test TTS]")
    result = asyncio.run(engine.text_to_speech("Hello, I am JARVIS. System online."))
    print(result)

if __name__ == "__main__":
    main()
