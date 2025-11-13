"""
简单的测试服务器
提供Token生成API和静态文件服务
方便本地测试
"""

import os
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from dotenv import load_dotenv
from livekit import api
import json

# 加载环境变量
load_dotenv()


class TestServerHandler(BaseHTTPRequestHandler):
    """HTTP请求处理器"""
    
    def do_GET(self):
        """处理GET请求"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Token生成API
        if path == "/api/token":
            self.handle_token_request(parsed_path)
        # 提供client.html
        elif path == "/" or path == "/client.html":
            self.serve_client_html()
        # 其他静态文件
        else:
            self.send_error(404, "Not Found")
    
    def handle_token_request(self, parsed_path):
        """处理Token生成请求"""
        # 解析查询参数
        query_params = parse_qs(parsed_path.query)
        room_name = query_params.get("room", ["test-room"])[0]
        identity = query_params.get("identity", ["user"])[0]
        valid_hours = int(query_params.get("hours", ["24"])[0])
        
        # 获取LiveKit配置
        api_key = os.getenv("LIVEKIT_API_KEY")
        api_secret = os.getenv("LIVEKIT_API_SECRET")
        livekit_url = os.getenv("LIVEKIT_URL", "wss://bot-8f2t5p6r.livekit.cloud")
        
        if not api_key or not api_secret:
            self.send_json_response({
                "error": "未找到LIVEKIT_API_KEY或LIVEKIT_API_SECRET"
            }, status_code=500)
            return
        
        try:
            # 生成令牌
            token = api.AccessToken(api_key, api_secret)
            token.with_identity(identity)
            token.with_name(identity)
            token.with_grants(api.VideoGrants(
                room_join=True,
                room=room_name,
                can_publish=True,
                can_subscribe=True,
            ))
            token.with_valid_for(f"{valid_hours}h")
            
            # 返回JSON响应
            self.send_json_response({
                "token": token.to_jwt(),
                "url": livekit_url,
                "room": room_name,
                "identity": identity,
            })
        except Exception as e:
            self.send_json_response({
                "error": str(e)
            }, status_code=500)
    
    def serve_client_html(self):
        """提供client.html文件"""
        try:
            # 读取client.html
            html_path = os.path.join(os.path.dirname(__file__), "client.html")
            with open(html_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            # 替换LiveKit URL
            livekit_url = os.getenv("LIVEKIT_URL", "wss://bot-8f2t5p6r.livekit.cloud")
            # 替换所有可能的URL格式
            import re
            content = re.sub(
                r"const LIVEKIT_URL = '[^']+';",
                f"const LIVEKIT_URL = '{livekit_url}';",
                content
            )
            
            # 替换Token获取函数，使用API自动获取
            api_token_code = """            // 自动从测试服务器获取Token
            async function getToken() {
                try {
                    const response = await fetch('/api/token?room=test-room&identity=user&hours=24');
                    const data = await response.json();
                    if (data.error) {
                        throw new Error(data.error);
                    }
                    console.log('Token获取成功');
                    return data.token;
                } catch (error) {
                    console.error('获取Token失败:', error);
                    // 降级到手动输入
                    const token = prompt('自动获取Token失败，请输入LiveKit访问令牌（Token）：');
                    return token;
                }
            }"""
            
            # 替换原有的getToken函数（在DOMContentLoaded内部）
            pattern = r"// 获取访问令牌的函数[\s\S]*?async function getToken\(\) \{[\s\S]*?\}"
            content = re.sub(pattern, api_token_code, content)
            
            # 发送响应
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(content.encode("utf-8"))
        except Exception as e:
            self.send_error(500, f"Error: {str(e)}")
    
    def send_json_response(self, data, status_code=200):
        """发送JSON响应"""
        self.send_response(status_code)
        self.send_header("Content-type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"[{self.address_string()}] {format % args}")


def run_server(port=8000):
    """启动测试服务器"""
    server_address = ("", port)
    httpd = HTTPServer(server_address, TestServerHandler)
    
    print("\n" + "="*60)
    print("🚀 LiveKit测试服务器已启动")
    print("="*60)
    print(f"\n📍 访问地址:")
    print(f"   http://localhost:{port}")
    print(f"\n💡 使用说明:")
    print(f"   1. 确保Agent已启动: python agent.py dev")
    print(f"   2. 在浏览器打开: http://localhost:{port}")
    print(f"   3. 点击'连接并开始'按钮")
    print(f"   4. Token会自动获取，无需手动输入")
    print(f"\n📱 手机访问:")
    print(f"   1. 确保手机和电脑在同一WiFi")
    print(f"   2. 在手机浏览器访问: http://你的电脑IP:{port}")
    print(f"\n按 Ctrl+C 停止服务器")
    print("="*60 + "\n")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n服务器已停止")
        httpd.shutdown()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="启动LiveKit测试服务器")
    parser.add_argument("--port", type=int, default=8000, help="服务器端口（默认：8000）")
    
    args = parser.parse_args()
    
    # 检查环境变量
    if not os.getenv("LIVEKIT_API_KEY") or not os.getenv("LIVEKIT_API_SECRET"):
        print("❌ 错误：未找到LIVEKIT_API_KEY或LIVEKIT_API_SECRET")
        print("   请确保.env文件中已配置这些值")
        sys.exit(1)
    
    run_server(args.port)

