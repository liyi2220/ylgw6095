# J.A.R.V.I.S. System Architecture

## 系统概述

J.A.R.V.I.S. 是一个模块化的 AI 办公室系统，采用分层架构设计：

```
┌─────────────────────────────────────────┐
│           Holographic UI Layer          │  ← 浏览器控制台
├─────────────────────────────────────────┤
│           Voice Interface Layer         │  ← 语音输入/输出
├─────────────────────────────────────────┤
│           AI Core Engine Layer          │  ← LLM 处理 / 意图识别
├─────────────────────────────────────────┤
│         System Integration Layer        │  ← 设备控制 / 系统监控
└─────────────────────────────────────────┘
```

## 核心模块

### 1. AI Assistant (`core/ai_assistant.py`)
- 负责自然语言理解与对话管理
- 调用外部 LLM API (OpenAI / Ollama)
- 维护对话上下文

### 2. Voice Engine (`core/voice_engine.py`)
- **STT**: 使用 whisper 将语音转为文本
- **TTS**: 使用 edge-tts 或 pyttsx3 合成贾维斯风格语音

### 3. System Monitor (`core/system_monitor.py`)
- 实时采集 CPU / 内存 / 磁盘 / 网络数据
- 异常预警与自动报告

### 4. Web Interface (`interface/`)
- 贾维斯主题全息控制台
- 实时数据可视化
- 语音交互按钮

## 数据流

```
用户语音 → STT → 文本 → AI Core → 意图识别 → 执行动作
                                              ↓
                                    生成响应 → TTS → 语音输出
                                    ↓
                                    更新 UI → 浏览器控制台
```

## 扩展计划

- [ ] 支持本地 LLM (Ollama / LM Studio)
- [ ] 接入智能家居协议 (HomeKit / Matter)
- [ ] 3D 全息投影界面 (WebGL / Three.js)
- [ ] 多用户身份识别
