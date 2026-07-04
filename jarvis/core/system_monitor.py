import asyncio
import json
import random
from datetime import datetime
from typing import Dict, List

class SystemMonitor:
    """贾维斯系统监控模块 — 实时采集硬件状态"""
    
    def __init__(self, config_path: str = "jarvis/config/settings.json") -> None:
        with open(config_path, "r", encoding="utf-8") as f:
            self.config = json.load(f)
        self.interval = self.config["system"]["monitor_interval"]
        self.history: List[Dict] = []
        self.running = False
    
    def get_status(self) -> Dict:
        """获取当前系统状态（模拟数据，可替换为 psutil）"""
        import random
        status = {
            "timestamp": datetime.now().isoformat(),
            "cpu": {
                "usage_percent": round(random.uniform(5, 35), 1),
                "temperature_c": round(random.uniform(40, 65), 1),
                "cores": 8
            },
            "memory": {
                "total_gb": 32.0,
                "used_gb": round(random.uniform(8, 14), 1),
                "usage_percent": round(random.uniform(25, 45), 1)
            },
            "storage": {
                "total_gb": 1024.0,
                "used_gb": round(random.uniform(300, 500), 1),
                "usage_percent": round(random.uniform(30, 50), 1)
            },
            "network": {
                "status": "connected",
                "download_mbps": round(random.uniform(50, 300), 1),
                "upload_mbps": round(random.uniform(20, 100), 1)
            },
            "power": {
                "source": "AC",
                "battery_percent": None
            }
        }
        self.history.append(status)
        if len(self.history) > 100:
            self.history.pop(0)
        return status
    
    def get_history(self, count: int = 10) -> List[Dict]:
        return self.history[-count:]
    
    def format_report(self, status: Dict) -> str:
        return (
            f"System Status Report — {status['timestamp']}\n"
            f"  CPU: {status['cpu']['usage_percent']}% @ {status['cpu']['temperature_c']}°C\n"
            f"  Memory: {status['memory']['used_gb']:.1f} / {status['memory']['total_gb']:.1f} GB ({status['memory']['usage_percent']}%)\n"
            f"  Storage: {status['storage']['used_gb']:.1f} / {status['storage']['total_gb']:.1f} GB ({status['storage']['usage_percent']}%)\n"
            f"  Network: ↓{status['network']['download_mbps']:.1f} Mbps ↑{status['network']['upload_mbps']:.1f} Mbps"
        )


def main():
    monitor = SystemMonitor()
    print("=" * 60)
    print("J.A.R.V.I.S. System Monitor v1.0")
    print("=" * 60)
    for _ in range(3):
        status = monitor.get_status()
        print(monitor.format_report(status))
        print("-" * 60)

if __name__ == "__main__":
    main()
