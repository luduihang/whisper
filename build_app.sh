#!/bin/bash
# Voice Typer 打包脚本

set -e

echo "📦 开始打包 Voice Typer..."

cd "$(dirname "$0")"

# 打包参数
pyinstaller --name "Voice Typer" \
    --windowed \
    --onefile \
    --clean \
    --noconfirm \
    --additional-hooks-dir=. \
    voice_typer_gui.py

echo "✅ 打包完成！"
echo ""
echo "📍 应用位置: dist/Voice Typer.app"
echo ""
echo "💡 使用方法:"
echo "   1. 双击打开应用"
echo "   2. 输入并保存你的 Groq API Key"
echo "   3. 点击 '测试 API' 验证功能"
echo "   4. 在系统偏好设置中配置快捷键 (如需)"