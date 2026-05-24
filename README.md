# Voice Typer - 语音输入工具

一个 macOS 上的语音转文字输入工具，使用 Groq API 的 Whisper 模型进行语音识别。

## 功能特性

- 🎤 **一键录音**: 按住 `Ctrl+Shift` 然后松开开始/停止录音
- ✋ **松开即输入**: 停止录音后自动将转写文字输入到当前光标位置
- 🔄 **实时转写**: 使用 Groq API 的 Whisper-large-v3-turbo 模型进行转写
- ⌨️ **智能输入**: 使用剪贴板方式输入文字，不干扰正常复制粘贴
- 🌐 **代理支持**: 自动检测并使用终端代理设置

## 使用方法

### 1. 配置代理（如需要）

如果在中国大陆访问 Groq API 需要代理：

```bash
# 开启代理（根据你的代理工具命令）
proxy_on

# 或设置环境变量
export http_proxy=http://127.0.0.1:7890
export https_proxy=http://127.0.0.1:7890
```

### 2. 运行程序

```bash
python voice_typer.py
```

### 3. 使用快捷键

| 操作 | 快捷键 |
|------|--------|
| 开始录音 | 按住 `Ctrl+Shift`，然后松开 |
| 停止录音 | 按住 `Ctrl+Shift`，然后松开（再次按压） |
| 退出程序 | `Ctrl+C` |

### 4. 录音流程

1. 按住 **Ctrl+Shift** 组合键
2. 松开组合键 → 开始录音
3. 对着麦克风说话
4. 再次按住并松开 **Ctrl+Shift** → 停止录音
5. 转写文字自动输入到当前光标位置

## 安装依赖

### 系统依赖

#### sox（音频录制工具）

```bash
brew install sox
```

### Python 依赖

```bash
pip install groq pynput pyperclip httpx[socks]
```

或使用项目中的 requirements.txt：

```bash
pip install -r requirements.txt
```

### 配置文件

确保 `.env` 文件包含你的 Groq API Key:

```
GROQ_API=your_api_key_here
```

## 权限要求

程序需要以下权限才能正常工作：

1. **麦克风权限**: 系统会提示授权麦克风访问
2. **辅助功能权限**: 
   - 前往 **系统偏好设置 > 安全性与隐私 > 隐私 > 辅助功能**
   - 添加并允许 Python（或你的终端应用）控制电脑

## 故障排除

### sox 报错 "device or resource busy"
可能是其他程序正在使用音频设备，关闭其他录音应用后重试。

### 无法输入文字
确保程序有辅助功能权限（系统偏好设置 > 安全性与隐私 > 隐私 > 辅助功能）

### 代理相关错误
```
ImportError: Using SOCKS proxy, but the 'socksio' package is not installed
```
解决方法：
```bash
pip install httpx[socks]
```

### Groq API 连接错误
- 确认已开启代理
- 确认 `.env` 文件中的 API Key 正确
- 检查网络连接

## 项目文件

- `voice_typer.py` - 主程序
- `main.py` - 原始示例代码
- `.env` - API Key 配置
- `requirements.txt` - Python 依赖列表