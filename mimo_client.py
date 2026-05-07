import requests
from config import Config

class DeepSeekClient:
    def __init__(self):
        self.api_key = Config.API_KEY
        self.api_url = Config.API_URL
        self.model = Config.MODEL_NAME
        self.max_tokens = Config.MAX_TOKENS
        self.temperature = Config.TEMPERATURE
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        })
    
    def chat(self, messages):
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature
        }
        
        try:
            response = self.session.post(
                f"{self.api_url}/chat/completions",
                json=payload,
                timeout=60
            )
            response.raise_for_status()
            result = response.json()
            return {
                "content": result["choices"][0]["message"]["content"],
                "usage": result.get("usage", {})
            }
        except requests.exceptions.RequestException as e:
            return {
                "content": f"请求出错: {str(e)}",
                "usage": {}
            }
    
    def stream_chat(self, messages):
        # 检查是否有 API Key
        if not self.api_key or self.api_key == "填入你的DeepSeek_API_Key":
            yield "[演示模式] 请在 .env 文件中填入你的 DeepSeek API Key"
            return
        
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            "stream": True
        }
        
        try:
            print("→ 正在调用 DeepSeek API...")
            response = self.session.post(
                f"{self.api_url}/chat/completions",
                json=payload,
                stream=True,
                timeout=120
            )
            response.raise_for_status()
            
            for line in response.iter_lines():
                if line:
                    line = line.decode("utf-8")
                    if line.startswith("data: "):
                        data = line[6:]
                        if data != "[DONE]":
                            import json
                            try:
                                chunk = json.loads(data)
                                if "choices" in chunk and len(chunk["choices"]) > 0:
                                    delta = chunk["choices"][0].get("delta", {})
                                    content = delta.get("content", "")
                                    if content:
                                        yield content
                            except:
                                pass
        except requests.exceptions.RequestException as e:
            yield f"请求出错: {str(e)}"

def main():
    client = DeepSeekClient()
    
    print("=" * 50)
    print("DeepSeek AI 智能助手")
    print("=" * 50)
    print("输入 'quit' 或 'exit' 退出")
    print()
    
    messages = []
    
    while True:
        user_input = input("你: ").strip()
        
        if user_input.lower() in ["quit", "exit", "退出"]:
            print("再见！")
            break
        
        if not user_input:
            continue
        
        messages.append({"role": "user", "content": user_input})
        
        print("AI: ", end="", flush=True)
        full_response = ""
        for chunk in client.stream_chat(messages):
            print(chunk, end="", flush=True)
            full_response += chunk
        print()
        
        messages.append({"role": "assistant", "content": full_response})
        print()

if __name__ == "__main__":
    main()
