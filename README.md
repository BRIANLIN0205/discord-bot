# Discord Bot Project

## 📌 專案簡介
本專案是一個使用 **Python + discord.py** 開發的 Discord Bot，  
採用 **Cog（模組化）架構**，將不同功能拆分為獨立模組，方便維護與擴充。

---

## 🧩 功能模組說明（Cogs）

| 模組 範例| 說明 |
|----|----|
| admin.py | 管理員指令（如權限、管理功能） |
| autoleave.py | 自動離開語音頻道功能 |
| dm_handler.py | 私訊（DM）事件與處理 |
| fun.py | 娛樂 / 趣味指令 |
| music.py | 音樂播放相關功能 |
| reminder.py | 提醒 / 定時功能 |
| roll.py | 擲骰 / 隨機功能 |
| TTS.py | 文字轉語音（Text-to-Speech） |
| voice_events.py | 語音頻道事件監聽 |
| voice_join.py | 語音加入處理 |
| loader.py | Cog 載入與管理 |
| module_manager.py | 模組管理系統 |

---
```
project/
├─ bot.py                 # Bot 主程式
├─ cogs/
│  ├─ __init__.py
│  ├─ admin.py
│  ├─ autoleave.py
│  ├─ dm_handler.py
│  ├─ fun.py
│  ├─ loader.py
│  ├─ module_manager.py
│  ├─ music.py
│  ├─ reminder.py
│  ├─ roll.py
│  ├─ TTS.py
│  ├─ voice_events.py
│  └─ voice_join.py
└─ README.md
```


## 💻 環境需求
- Python 3.9 以上
- discord.py
- FFmpeg（音樂 / TTS 功能需要）
- gTTS
- yt-dlp

⚠️ `asyncio` 為 Python 內建模組，無需額外安裝

---

## 📦 套件安裝

### 安裝 Python 套件
```bash
pip install -U discord.py gTTS yt-dlp
