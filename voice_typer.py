#!/usr/bin/env python3
"""
Voice Typer - 语音输入工具
使用 Groq Whisper API 进行语音转文字
"""

import os
import sys
import time
import subprocess
import pyperclip
import json
from groq import Groq

# ============== 配置 ==============
CONFIG_FILE = os.path.expanduser("~/.voice_typer_config.json")
GROQ_MODEL = "whisper-large-v3-turbo"

# ============== 状态 ==============
client = None

# ============== 配置管理 ==============

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                return json.load(f)
        except:
            pass
    return {}

def get_client():
    global client
    if not client:
        api_key = load_config().get("api_key", "")
        if api_key:
            client = Groq(api_key=api_key)
    return client

# ============== 转写（只做转写，不录音）==============

def transcribe_audio(audio_file):
    cli = get_client()
    if not cli:
        print("❌ 请先配置 API Key")
        return None
    
    if not os.path.exists(audio_file):
        print("❌ 音频文件不存在")
        return None
    
    file_size = os.path.getsize(audio_file)
    if file_size < 1000:
        print("⚠️  音频文件过小")
        return None
    
    print(f"📁 文件大小: {file_size} bytes")
    
    try:
        with open(audio_file, "rb") as file:
            transcription = cli.audio.transcriptions.create(
                file=("audio.wav", file.read(), "audio/wav"),
                model=GROQ_MODEL,
                temperature=0,
            )
            return transcription.text
    except Exception as e:
        print(f"❌ 转写失败: {e}")
        return None

# ============== 配置向导 ==============

def configure():
    config = load_config()
    
    print("\n" + "="*50)
    print("🔧 配置向导")
    print("="*50)
    
    current_key = config.get("api_key", "")
    if current_key:
        print(f"\n当前 API Key: {current_key[:10]}...{current_key[-4:]}")
        change = input("\n是否更换? (y/N): ").strip().lower()
        if change != 'y':
            print("配置保持不变")
            return
    
    print("\n请输入 Groq API Key:")
    print("(从 https://console.groq.com/keys 获取)")
    
    api_key = input("\nAPI Key: ").strip()
    
    if not api_key:
        print("❌ API Key 不能为空")
        return
    
    config["api_key"] = api_key
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)
    
    print("\n✅ 配置已保存！")
    print("   运行: python voice_typer.py --configure")

# ============== 主程序 ==============

def main():
    config = load_config()
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "--configure":
            configure()
            return
        elif cmd == "--transcribe":
            if len(sys.argv) > 2:
                audio_file = sys.argv[2]
                print("\n⏹️ 正在转写...")
                print("─"*50)
                text = transcribe_audio(audio_file)
                print("─"*50)
                if text:
                    print(f"📝 转写结果:\n{text}")
                    pyperclip.copy(text.strip())
                    print("\n✅ 已复制到剪贴板")
                else:
                    print("❌ 转写失败")
                return
            else:
                print("用法: python voice_typer.py --transcribe <音频文件>")
                return
        elif cmd == "--help":
            print("""
🎤 Voice Typer

用法:
  python voice_typer.py --transcribe <音频文件>  转写音频
  python voice_typer.py --configure            配置 API Key
  python voice_typer.py --help                帮助
""")
            return
    
    # 无参数：检查配置
    if not config.get("api_key"):
        print("\n⚠️  请先配置 API Key")
        print("   运行: python voice_typer.py --configure")
        return
    
    print("\n" + "="*50)
    print("🎤 Voice Typer")
    print("="*50)
    print("\n这个脚本需要配合 Hammerspoon 使用")
    print("快捷键: ⌘⌃Q 开始/停止录音")
    print("\n直接运行会启动监听模式（已弃用）")

if __name__ == "__main__":
    main()