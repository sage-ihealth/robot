# 🧪 测试指南

本指南提供了多种测试LiveKit视觉识别demo的方法，从最简单到最灵活。

## 🚀 方法一：使用测试服务器（最简单，推荐）

这是最简单的测试方法，Token会自动生成，无需手动操作。

### 步骤：

1. **启动Agent服务**（第一个终端）
```bash
python agent.py dev
```

看到以下输出说明启动成功：
```
INFO livekit.agents - registered worker
```

2. **启动测试服务器**（第二个终端）
```bash
python test_server.py
```

服务器会在 `http://localhost:8000` 启动

3. **打开浏览器测试**
   - 在浏览器访问：`http://localhost:8000`
   - 点击"连接并开始"按钮
   - 允许浏览器访问摄像头和麦克风
   - Token会自动获取，无需手动输入！

4. **开始测试**
   - 拿起一个物品对着摄像头
   - 说："我手里拿的是什么？"
   - AI会分析画面并用中文语音回答

### 📱 手机测试

1. 确保手机和电脑在同一WiFi网络
2. 查看电脑的IP地址：
   ```bash
   # macOS/Linux
   ifconfig | grep "inet " | grep -v 127.0.0.1
   
   # Windows
   ipconfig
   ```
3. 在手机浏览器访问：`http://你的电脑IP:8000`
4. 按照上面的步骤操作

---

## 🔧 方法二：使用LiveKit Playground（官方推荐）

LiveKit提供了官方的Playground工具，非常适合快速测试。

### 步骤：

1. **启动Agent服务**
```bash
python agent.py dev
```

2. **获取Playground URL**
   Agent启动后，会显示一个URL，类似：
   ```
   https://agents-playground.livekit.io/#...
   ```

3. **打开Playground**
   - 点击终端中显示的URL，或复制到浏览器打开
   - 允许摄像头和麦克风访问
   - 开始对话！

**优点**：无需配置，开箱即用  
**缺点**：需要网络访问LiveKit Playground服务

---

## 🛠️ 方法三：手动生成Token（最灵活）

如果你需要自定义房间名、用户身份等，可以使用这个方法。

### 步骤：

1. **启动Agent服务**
```bash
python agent.py dev
```

2. **生成Token**
```bash
python generate_token.py
```

这会生成一个Token并显示在终端中。

**自定义选项**：
```bash
# 指定房间名
python generate_token.py --room my-room

# 指定用户身份
python generate_token.py --identity alice

# 指定有效期（小时）
python generate_token.py --hours 48

# 组合使用
python generate_token.py --room test-room --identity user123 --hours 12
```

3. **使用Token**
   - 复制生成的Token
   - 在浏览器打开 `client.html`
   - 点击"连接并开始"
   - 在弹出的对话框中粘贴Token
   - 允许摄像头和麦克风访问

4. **开始测试**
   - 拿起物品对着摄像头
   - 说："我手里拿的是什么？"

---

## 🎯 测试场景

### 基础测试

1. **物品识别**
   - 拿起一个苹果，问："我手里拿的是什么？"
   - 拿起一本书，问："这是什么？"
   - 拿起手机，问："帮我看看这个"

2. **颜色识别**
   - 拿起彩色物品，问："这是什么颜色的？"

3. **细节描述**
   - 问："详细描述一下这个物品"

### 进阶测试

1. **多物品场景**
   - 同时拿多个物品，问："我手里有哪些东西？"

2. **环境识别**
   - 问："你看到什么？"（不拿物品，让AI描述环境）

3. **交互测试**
   - 连续提问，测试对话流畅度
   - 测试长时间对话

---

## ✅ 验证清单

测试前请确认：

- [ ] Agent已成功启动（看到"registered worker"）
- [ ] `.env`文件配置正确（LIVEKIT_URL、API_KEY、API_SECRET、OPENAI_API_KEY）
- [ ] 浏览器已允许摄像头和麦克风权限
- [ ] 网络连接正常
- [ ] 摄像头和麦克风设备正常工作

---

## 🐛 常见问题排查

### 问题1：Agent无法启动

**症状**：运行 `python agent.py dev` 报错

**排查**：
```bash
# 检查依赖是否安装
pip install -r requirements.txt

# 检查环境变量
cat .env | grep LIVEKIT
cat .env | grep OPENAI
```

### 问题2：客户端连接失败

**症状**：点击"连接并开始"后显示错误

**排查**：
- 确认Agent已启动
- 检查Token是否有效（未过期）
- 确认LIVEKIT_URL配置正确
- 检查网络连接

### 问题3：AI听不到我说话

**症状**：说话后AI没有反应

**排查**：
- 确认浏览器已允许麦克风权限
- 检查麦克风设备是否正常
- 查看浏览器控制台是否有错误
- 确认Agent日志中是否有音频输入

### 问题4：AI看不到画面

**症状**：AI无法识别物品

**排查**：
- 确认浏览器已允许摄像头权限
- 检查摄像头画面是否正常显示
- 确认`video_enabled=True`（已在agent.py中设置）
- 查看Agent日志中是否有视频帧接收

### 问题5：Token生成失败

**症状**：运行 `python generate_token.py` 报错

**排查**：
```bash
# 检查环境变量
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('LIVEKIT_API_KEY'))"
```

---

## 📊 性能测试

### 延迟测试

1. 记录从说话到AI开始回答的时间
2. 记录从AI开始回答到回答完成的时间
3. 测试不同网络环境下的表现

### 准确性测试

1. 测试不同物品的识别准确率
2. 测试不同光线条件下的表现
3. 测试不同角度的识别效果

---

## 🎉 测试成功标志

如果看到以下情况，说明测试成功：

1. ✅ Agent启动后显示"registered worker"
2. ✅ 客户端成功连接到房间
3. ✅ 摄像头画面正常显示
4. ✅ 说话时能看到音频指示器
5. ✅ AI能够识别物品并用中文回答
6. ✅ 对话流畅，延迟较低

---

## 📝 测试记录模板

建议记录每次测试的结果：

```
测试时间：2024-XX-XX XX:XX
测试方法：方法一（测试服务器）
测试物品：苹果
提问："我手里拿的是什么？"
AI回答：[记录回答内容]
延迟：[记录延迟时间]
准确性：[好/一般/差]
备注：[其他观察]
```

---

**祝你测试顺利！** 🚀

