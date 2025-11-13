"""
LiveKit Vision Agent - 物体识别Demo
通过手机摄像头实时识别用户手里拿的物品
"""

from dotenv import load_dotenv
from livekit import agents
from livekit.agents import Agent, AgentSession, RoomInputOptions
from livekit.plugins import openai

# 加载环境变量
load_dotenv()


class VisionAssistant(Agent):
    """智能视觉助手 - 通过摄像头识别物品"""

    def __init__(self) -> None:
        super().__init__(
            instructions="""你是一个智能视觉助手。你可以通过用户的摄像头观察他们手里拿的物品并进行识别。

当用户问你'我手里拿的是什么'或类似问题时，请观察视频画面中的物品，然后给出描述，包括：
1. 物品的名称
2. 物品的颜色
3. 物品的形状和特征

请用中文回答，语气友好自然，回答简洁明了。""",
            # 使用OpenAI的Realtime API，支持视频输入
            llm=openai.realtime.RealtimeModel(
                voice="alloy",
                temperature=0.8,
                modalities=["text", "audio", "video"],  # 启用视频模态
            ),
        )


async def entrypoint(ctx: agents.JobContext):
    """Agent入口函数"""

    # 创建AgentSession
    session = AgentSession()

    # 启动session，启用视频输入
    await session.start(
        agent=VisionAssistant(),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            video_enabled=True,  # 启用视频输入！这样agent会自动接收摄像头画面
        ),
    )

    # 发送欢迎消息
    await session.generate_reply(
        instructions="用中文向用户打招呼，告诉他们你是智能视觉助手，可以帮助识别他们手里拿的物品。请他们打开摄像头并问问题。"
    )


if __name__ == "__main__":
    # 使用CLI启动agent
    agents.cli.run_app(
        agents.WorkerOptions(
            entrypoint_fnc=entrypoint,
        )
    )
