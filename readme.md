# 🤖 AI物品识别机器人

通过手机摄像头实时识别用户手里拿的物品，基于LiveKit和OpenAI GPT-4o视觉模型。

## 功能特点

- 📹 实时视频流处理
- 🎤 语音交互（语音提问，AI语音回答）
- 🧠 GPT-4o视觉模型识别物品
- 📱 支持手机浏览器访问
- 🌐 基于WebRTC的低延迟通信
- 🔐 内置Token生成工具，快速上手
- 🛡️ 自动CDN故障切换，提升可靠性

## 系统架构

本项目包含两个主要部分：

1. **Agent服务端** ([agent.py](agent.py)) - Python后端，运行LiveKit Agent处理视频和音频
2. **Web客户端** ([client.html](client.html)) - HTML页面，在浏览器中打开摄像头并连接

## 前置要求

### 1. LiveKit服务器

你需要一个LiveKit服务器。有两种选择：

**选项A：使用LiveKit Cloud（推荐新手）**
- 访问 https://cloud.livekit.io/
- 注册账号并创建项目
- 获取 `LIVEKIT_URL`、`LIVEKIT_API_KEY` 和 `LIVEKIT_API_SECRET`

**选项B：自建LiveKit服务器**
- 参考文档：https://docs.livekit.io/home/self-hosting/deployment/

### 2. OpenAI API

- 访问 https://platform.openai.com/
- 创建API密钥
- 确保账户有GPT-4o模型的访问权限

### 3. Python环境

- Python 3.9或更高版本
- pip包管理器

## 快速开始

### 步骤1：克隆并安装依赖

```bash
# 进入项目目录
cd ai_robot

# 创建虚拟环境（推荐）
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 或 Windows: venv\Scripts\activate

# 安装依赖
pip3 install -r requirements.txt
```

### 步骤2：配置环境变量

创建 `.env` 文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的配置：

```env
# LiveKit配置
LIVEKIT_URL=wss://your-project.livekit.cloud
LIVEKIT_API_KEY=APIxxxxxxxxxxxxxxx
LIVEKIT_API_SECRET=your_secret_key

# OpenAI配置
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
```

### 步骤3：启动Agent服务

```bash
python agent.py dev
```

如果看到类似以下输出，说明Agent启动成功：

```
INFO:object-detection-agent:正在预热视觉识别模型...
INFO:livekit-agents:Worker started
```

### 步骤4：生成访问令牌（Token）

使用项目自带的Token生成工具：

```bash
python3 generate_token.py
```

这会生成一个24小时有效的访问令牌。你也可以自定义参数：

```bash
# 自定义房间名、用户身份和有效期
python3 generate_token.py --room my-room --identity user123 --hours 48
```

复制生成的Token（整个一长串字符），稍后会用到。

**可选方式：使用LiveKit CLI**

```bash
# 安装LiveKit CLI
brew install livekit  # macOS

# 生成Token
livekit-cli create-token \
  --api-key $LIVEKIT_API_KEY \
  --api-secret $LIVEKIT_API_SECRET \
  --join --room test-room \
  --identity user \
  --valid-for 24h
```

### 步骤5：打开Web客户端

1. 用浏览器打开 [client.html](client.html)（建议使用Chrome或Safari）

2. 点击"连接并开始"按钮

3. 在弹出的输入框中粘贴刚才生成的Token

4. 允许浏览器访问摄像头和麦克风

5. 等待连接成功，状态显示"✅ 已连接！可以开始提问了"

### 步骤6：开始使用

1. 拿起一个物品对着摄像头
2. 说："我手里拿的是什么？"
3. AI会分析视频画面并语音回答你

## 📱 手机访问

要在手机上使用：

1. 确保手机和电脑在同一WiFi网络
2. 将 `client.html` 部署到Web服务器，或使用：

```bash
# 使用Python启动简单HTTP服务器
python3 -m http.server 8000
```

3. 在手机浏览器访问：`http://你的电脑IP:8000/client.html`
4. 按照上面的步骤操作

## 技术栈

- **LiveKit** - WebRTC媒体服务器
- **LiveKit Agents** - Python Agent框架
- **OpenAI GPT-4o** - 视觉语言模型
- **LiveKit Client SDK** - 浏览器端WebRTC客户端

## 常见问题

### Q: client.html显示"LiveKit客户端库加载失败"？
A: 这通常是网络问题。页面会自动尝试备用CDN加载。如果仍然失败：
- 检查网络连接
- 尝试刷新页面
- 检查浏览器控制台的详细错误信息

### Q: generate_token.py报错"AttributeError: 'AccessToken' object has no attribute..."？
A: 确保使用最新版本的livekit库：
```bash
pip install --upgrade livekit
```

### Q: Agent无法连接到LiveKit服务器？
A: 检查 `.env` 文件中的配置是否正确，确保URL格式为 `wss://...`

### Q: 客户端显示连接失败？
A: 确保Token有效且未过期，检查LiveKit服务器是否正常运行，确认Agent服务已启动

### Q: AI无法识别物品？
A: 确保摄像头画面清晰，光线充足，物品在画面中清晰可见

### Q: 想支持其他语言？
A: 修改 [agent.py](agent.py:26) 中的系统提示词，将"请用中文回答"改为其他语言

### Q: Token过期了怎么办？
A: 重新运行 `python3 generate_token.py` 生成新的Token即可

## 项目结构

```
ai_robot/
├── agent.py            # LiveKit Agent主程序
├── client.html         # Web客户端界面
├── generate_token.py   # Token生成工具
├── requirements.txt    # Python依赖
├── .env.example       # 环境变量示例
├── .env               # 实际配置（不要提交到Git）
├── QUICKSTART.md      # 快速开始指南
└── README.md          # 本文档
```

## 进阶定制

### 修改识别提示词

编辑 [agent.py](agent.py:26-41) 中的 `system` 消息内容来定制AI的行为。

### 调整视频帧采样率

在 [agent.py](agent.py:94) 的 `on_user_speech_committed` 函数中可以控制何时发送视频帧。

### 更换语音模型

修改 [agent.py](agent.py:58-61) 中的模型配置：
- `stt`: 语音转文字
- `llm`: 语言模型
- `tts`: 文字转语音

## 参考文档

- [LiveKit Agents文档](https://docs.livekit.io/agents/)
- [LiveKit Vision功能](https://docs.livekit.io/agents/build/vision/)
- [OpenAI GPT-4o文档](https://platform.openai.com/docs/models/gpt-4o)

## 更新日志

### 最近更新

**2024年 - 稳定性改进**
- ✅ 修复 `generate_token.py` 中的 `with_valid_for` 方法错误，改用正确的 `with_ttl()` API
- ✅ 为 `client.html` 添加LiveKit库自动故障切换机制（unpkg → jsdelivr）
- ✅ 改进客户端错误处理和用户提示信息
- ✅ 更新文档，添加更详细的故障排除指南

## 许可证

MIT License

---

**享受你的AI视觉助手！** 🎉
