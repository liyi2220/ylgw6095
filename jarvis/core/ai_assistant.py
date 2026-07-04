from __future__ import annotations
import json
import os
import time
from typing import Dict, Optional

class JARVISAssistant:
    """J.A.R.V.I.S. 核心 AI 助手"""
    
    WELCOME_MESSAGE = "Good day. I am JARVIS, your personal AI assistant. How may I assist you?"
    
    def __init__(self, config_path: str = "jarvis/config/settings.json") -> None:
        self.config = self._load_config(config_path)
        self.context: list[Dict[str, str]] = []
        self.awake = False
        self.user_name = "Sir"
        
    def _load_config(self, path: str) -> dict:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    
    def greet(self) -> str:
        """系统启动问候语"""
        hour = time.localtime().tm_hour
        if 5 <= hour < 12:
            greeting = "Good morning"
        elif 12 <= hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        return f"{greeting}, {self.user_name}. {self.WELCOME_MESSAGE}"
    
    def process_command(self, text: str) -> str:
        """处理用户指令"""
        text_lower = text.lower()
        
        # 唤醒检测
        if any(wake in text_lower for wake in self.config["wake_words"]):
            self.awake = True
            return f"At your service, {self.user_name}."
        
        if not self.awake:
            return "..."
        
        # 指令路由
        if "status" in text_lower or "状态" in text:
            return self._status_report()
        elif "weather" in text_lower or "天气" in text:
            return self._weather_report()
        elif "diagnostics" in text_lower or "诊断" in text:
            return self._run_diagnostics()
        elif "party" in text_lower or "派对" in text:
            return self._house_party_protocol()
        elif "shutdown" in text_lower or "关闭" in text:
            self.awake = False
            return f"Shutting down systems. Until next time, {self.user_name}."
        else:
            return self._chat_response(text)
    
    def _status_report(self) -> str:
        return (
            "All systems nominal. CPU at 12%, Memory at 34%. "
            "Network connection stable. No anomalies detected."
        )
    
    def _weather_report(self) -> str:
        return "The weather is currently clear with a temperature of 22 degrees Celsius."
    
    def _run_diagnostics(self) -> str:
        return "Running full system diagnostics... All subsystems operating within normal parameters."
    
    def _house_party_protocol(self) -> str:
        return "Initiating House Party Protocol. Lights, music, and atmosphere calibrated. Enjoy your evening, Sir!"
    
    def _chat_response(self, text: str) -> str:
        return f"I understand: '{text}'. I'm processing your request and will have a detailed response shortly."


def main():
    jarvis = JARVISAssistant()
    print("=" * 60)
    print(jarvis.greet())
    print("=" * 60)
    print("Commands: status / weather / diagnostics / party / shutdown")
    print("Type 'exit' to quit.\n")
    
    while True:
        try:
            user_input = input("[YOU] ").strip()
            if user_input.lower() in ("exit", "quit"):
                print("\nJARVIS: Goodbye, Sir.")
                break
            if not user_input:
                continue
            response = jarvis.process_command(user_input)
            print(f"JARVIS: {response}\n")
        except KeyboardInterrupt:
            print("\n\nJARVIS: System interrupted. Goodbye.")
            break

if __name__ == "__main__":
    main()
