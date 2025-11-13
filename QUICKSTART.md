# 🚀 快速开始指南

## 1. 安装依赖

```bash
pip install -r requirements.txt
```

## 2. 启动Agent

```bash
python agent.py dev
```

看到以下输出说明启动成功：
```
INFO livekit.agents - registered worker
```

## 3. 连接客户端

### 方法A：使用测试服务器（最简单，推荐）⭐

**无需手动生成Token，自动获取！**

1. **启动测试服务器**（新开一个终端）：
   ```bash
   python test_server.py
   ```

2. **在浏览器访问**：
   ```
   http://localhost:8000
   ```

3. **点击"连接并开始"按钮**

4. **允许摄像头和麦克风访问**

5. **开始对话！** Token会自动获取，无需手动输入

**📱 手机测试**：确保手机和电脑在同一WiFi，然后在手机浏览器访问 `http://你的电脑IP:8000`

### 方法B：使用LiveKit Playground（官方工具）

1. Agent启动后，会显示一个URL，类似：
   ```
   https://agents-playground.livekit.io/#...
   ```

2. 点击链接打开浏览器

3. 允许摄像头和麦克风访问

4. 说："我手里拿的是什么？"

### 方法C：手动生成Token

1. **生成Token**：
   ```bash
   python generate_token.py
   ```

2. **复制生成的Token**

3. **在浏览器打开 `client.html`**

4. **点击"连接并开始"，粘贴Token**

5. **允许摄像头和麦克风访问**

6. **开始对话！**

## 测试场景

拿起任何物品对着摄像头，然后说：
- "我手里拿的是什么？"
- "这是什么东西？"
- "帮我看看这个"

AI会通过摄像头观察并用中文语音回答你！

## 配置说明

配置文件：[.env](.env)

```env
# LiveKit服务器（已配置好）
LIVEKIT_URL=wss://bot-8f2t5p6r.livekit.cloud
LIVEKIT_API_KEY=APIHKEkH3c6YbRM
LIVEKIT_API_SECRET=tODMvV3zJo3I5P4OPlPHZRroYJ57A9ZWKHMxJh36EjN

# OpenAI API（已配置好）
OPENAI_API_KEY=sk-proj-...
```

## 故障排除

**问题：ModuleNotFoundError**
```bash
pip install -r requirements.txt
```

**问题：Agent无法连接**
- 检查网络连接
- 确认.env文件中的配置正确

**问题：AI听不到我说话**
- 确保已允许麦克风权限
- 检查麦克风设备是否正常

**问题：AI看不到画面**
- 确保已允许摄像头权限
- 检查摄像头设备是否正常
- 确认`video_enabled=True`（已设置）
