-- Voice Typer - Hammerspoon 快捷键监听
-- 监听 Option+V 来触发 Python 录音脚本

-- 获取脚本所在目录
local scriptPath = hs.spoons.resourcePath("voice_typer") .. "/voice_typer.py"
if not hs.fs.exists(scriptPath) then
    scriptPath = os.getenv("HOME") .. "/Documents/code/projects/whisper/voice_typer.py"
end

-- 状态追踪
local isRecording = false

-- 切换录音状态的函数
local function toggleRecording()
    if isRecording then
        -- 停止录音：发送 SIGTERM 给 sox 进程
        hs.execute("pkill -TERM -f 'sox.*voice_typer' || true")
        isRecording = false
        hs.notify.show("🎙️ 录音已停止", "正在转写...", "", false)
    else
        -- 开始录音
        isRecording = true
        hs.notify.show("🎙️ 开始录音", "按 Option+V 停止", "", false)
        
        -- 后台运行 Python 脚本
        hs.execute("python3 " .. scriptPath .. " --once 2>&1 &")
        
        -- 重置状态（脚本会处理录音）
        -- 注意：这个实现会启动完整的监听模式
        -- 需要配合 Python 脚本的 --once 参数
    end
end

-- 监听 Option+V
hs.hotkey.bind({}, "V", function()
    -- 检查 Option 键是否按下
    if hs.eventtap.checkKeyboardModifiers()["alt"] then
        toggleRecording()
    end
end)

hs.notify.show("🎤 Voice Typer 已加载", "按 Option+V 开始录音", "", false)