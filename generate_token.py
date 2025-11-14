# -*- coding: utf-8 -*-
"""
生成LiveKit访问令牌的工具脚本
用于测试客户端连接
"""

import os
import sys
from dotenv import load_dotenv
from livekit import api

# 加载环境变量
load_dotenv()


def create_token(room_name: str = "test-room", identity: str = "user", 
                 valid_hours: int = 24) -> str:
    """
    生成LiveKit访问令牌
    
    Args:
        room_name: 房间名称
        identity: 用户身份标识
        valid_hours: 令牌有效期（小时）
    
    Returns:
        生成的JWT令牌字符串
    """
    # 从环境变量获取LiveKit配置
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    
    if not api_key or not api_secret:
        print("❌ 错误：未找到LIVEKIT_API_KEY或LIVEKIT_API_SECRET")
        print("   请确保.env文件中已配置这些值")
        sys.exit(1)
    
    # 创建访问令牌
    token = api.AccessToken(api_key, api_secret)
    token.with_identity(identity)
    token.with_name(identity)
    
    # 设置房间权限
    token.with_grants(api.VideoGrants(
        room_join=True,
        room=room_name,
        can_publish=True,
        can_subscribe=True,
    ))

    # 设置有效期 (TTL in seconds)
    from datetime import timedelta
    token.with_ttl(timedelta(hours=valid_hours))

    return token.to_jwt()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="生成LiveKit访问令牌")
    parser.add_argument("--room", default="test-room", help="房间名称（默认：test-room）")
    parser.add_argument("--identity", default="user", help="用户身份（默认：user）")
    parser.add_argument("--hours", type=int, default=24, help="有效期（小时，默认：24）")
    
    args = parser.parse_args()
    
    # 生成令牌
    token = create_token(args.room, args.identity, args.hours)
    
    # 输出令牌
    print("\n" + "="*60)
    print("✅ LiveKit访问令牌已生成")
    print("="*60)
    print(f"\n房间名称: {args.room}")
    print(f"用户身份: {args.identity}")
    print(f"有效期: {args.hours}小时")
    print("\n令牌（Token）:")
    print("-"*60)
    print(token)
    print("-"*60)
    print("\n💡 提示：")
    print("   1. 复制上面的令牌")
    print("   2. 在client.html页面中粘贴使用")
    print("   3. 或使用以下命令快速复制到剪贴板：")
    print(f"      echo '{token}' | pbcopy  # macOS")
    print(f"      echo '{token}' | xclip -selection clipboard  # Linux")
    print("="*60 + "\n")

