import requests
from config import Config
from dataclasses import dataclass
from typing import List, Dict, Any
from enum import Enum

class AgentRole(Enum):
    INTENT_RECOGNITION = "意图识别Agent"
    RAG_RETRIEVAL = "RAG检索Agent"
    TICKET_GENERATION = "工单生成Agent"
    DEPARTMENT_DISPATCH = "跨部门调度Agent"
    CLOSED_LOOP = "闭环验证Agent"

@dataclass
class Ticket:
    id: str
    user_query: str
    intent: str = ""
    category: str = ""
    retrieved_knowledge: List[str] = None
    department: str = ""
    priority: str = "normal"
    status: str = "pending"
    response: str = ""
    user_feedback: str = ""
    
    def __post_init__(self):
        if self.retrieved_knowledge is None:
            self.retrieved_knowledge = []

class BaseAgent:
    def __init__(self, role: AgentRole):
        self.role = role
        self.client = DeepSeekAPIClient()
    
    def call_llm(self, prompt: str, system_prompt: str = "") -> str:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        return self.client.chat(messages)["content"]

class IntentRecognitionAgent(BaseAgent):
    def __init__(self):
        super().__init__(AgentRole.INTENT_RECOGNITION)
    
    def process(self, ticket: Ticket) -> Ticket:
        system_prompt = """你是一个专业的意图识别Agent。请分析用户的咨询内容，识别其意图并进行分类。
        分类包括：技术问题、产品咨询、售后投诉、功能建议、订单问题、其他。
        请以JSON格式返回：{"intent": "意图描述", "category": "分类"}"""
        
        prompt = f"用户咨询：{ticket.user_query}\n请识别意图和分类。"
        result = self.call_llm(prompt, system_prompt)
        
        try:
            import json
            parsed = json.loads(result)
            ticket.intent = parsed.get("intent", "")
            ticket.category = parsed.get("category", "其他")
        except:
            ticket.intent = result
            ticket.category = "其他"
        
        return ticket

class RAGRetrievalAgent(BaseAgent):
    def __init__(self):
        super().__init__(AgentRole.RAG_RETRIEVAL)
        self.knowledge_base = {
            "技术问题": [
                "常见技术问题FAQ：登录问题请检查网络连接；API调用失败请检查密钥配置",
                "历史工单案例：工单#1234 - 类似问题已通过重启服务解决"
            ],
            "产品咨询": [
                "产品文档：产品功能说明v2.0",
                "常见问题：关于价格套餐的说明"
            ],
            "售后投诉": [
                "售后处理流程：投诉处理SLA为24小时内响应",
                "历史案例：工单#5678 - 成功处理的类似投诉"
            ]
        }
    
    def process(self, ticket: Ticket) -> Ticket:
        category = ticket.category
        if category in self.knowledge_base:
            ticket.retrieved_knowledge = self.knowledge_base[category]
        else:
            ticket.retrieved_knowledge = ["通用知识库文档"]
        
        return ticket

class TicketGenerationAgent(BaseAgent):
    def __init__(self):
        super().__init__(AgentRole.TICKET_GENERATION)
    
    def process(self, ticket: Ticket) -> Ticket:
        system_prompt = """你是一个工单生成Agent。根据用户咨询和检索到的知识，生成标准化的工单内容，
        并确定需要分派的部门（研发、运维、产品、客服、其他）和优先级（high/medium/low）。"""
        
        knowledge_str = "\n".join(ticket.retrieved_knowledge)
        prompt = f"""用户咨询：{ticket.user_query}
意图：{ticket.intent}
分类：{ticket.category}
相关知识：{knowledge_str}

请生成工单内容并确定分派部门和优先级。"""
        
        result = self.call_llm(prompt, system_prompt)
        
        ticket.response = result
        ticket.department = "研发" if "研发" in result else "客服"
        ticket.priority = "high" if "high" in result.lower() else "medium"
        ticket.status = "dispatched"
        
        return ticket

class DepartmentDispatchAgent(BaseAgent):
    def __init__(self):
        super().__init__(AgentRole.DEPARTMENT_DISPATCH)
    
    def process(self, ticket: Ticket) -> Ticket:
        system_prompt = """你是一个跨部门调度Agent。协调研发、运维、产品等多部门协同处理工单，
        跟踪各环节处理进度，确保信息顺畅流转。"""
        
        prompt = f"""工单信息：
用户咨询：{ticket.user_query}
分派部门：{ticket.department}
优先级：{ticket.priority}

请生成跨部门协同处理方案。"""
        
        result = self.call_llm(prompt, system_prompt)
        ticket.response += f"\n\n[跨部门调度] {result}"
        ticket.status = "processing"
        
        return ticket

class ClosedLoopAgent(BaseAgent):
    def __init__(self):
        super().__init__(AgentRole.CLOSED_LOOP)
    
    def process(self, ticket: Ticket) -> Ticket:
        system_prompt = """你是一个闭环验证Agent。自动跟进工单处理进度，生成回访话术，
        收集用户反馈，评估处理结果是否满意。"""
        
        prompt = f"""工单已处理完成，请生成回访话术并总结处理结果。
用户咨询：{ticket.user_query}
处理结果：{ticket.response}"""
        
        result = self.call_llm(prompt, system_prompt)
        ticket.response += f"\n\n[闭环验证] {result}"
        ticket.status = "closed"
        
        return ticket

class DeepSeekAPIClient:
    def __init__(self):
        self.api_key = Config.API_KEY
        self.api_url = Config.API_URL
        self.model = Config.MODEL_NAME
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        })
    
    def chat(self, messages):
        if not self.api_key or self.api_key == "填入你的DeepSeek_API_Key":
            return {"content": "[演示模式] 请在 .env 文件中填入你的 DeepSeek API Key", "usage": {}}
        
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": Config.MAX_TOKENS,
            "temperature": Config.TEMPERATURE
        }
        
        try:
            print(f"  → 正在调用 DeepSeek API...")
            response = self.session.post(
                f"{self.api_url}/chat/completions",
                json=payload,
                timeout=120
            )
            response.raise_for_status()
            result = response.json()
            return {
                "content": result["choices"][0]["message"]["content"],
                "usage": result.get("usage", {})
            }
        except Exception as e:
            return {"content": f"[API调用失败] {str(e)}", "usage": {}}

class MultiAgentOrchestrator:
    def __init__(self):
        self.agents = [
            IntentRecognitionAgent(),
            RAGRetrievalAgent(),
            TicketGenerationAgent(),
            DepartmentDispatchAgent(),
            ClosedLoopAgent()
        ]
        self.ticket_counter = 0
    
    def process_ticket(self, user_query: str) -> Ticket:
        self.ticket_counter += 1
        ticket = Ticket(
            id=f"TICKET-{self.ticket_counter:06d}",
            user_query=user_query
        )
        
        print(f"\n{'='*60}")
        print(f"开始处理工单 {ticket.id}")
        print(f"{'='*60}")
        print(f"用户咨询: {user_query}")
        
        for agent in self.agents:
            print(f"\n[{agent.role.value}] 正在处理...")
            ticket = agent.process(ticket)
            print(f"✓ {agent.role.value} 处理完成")
        
        print(f"\n{'='*60}")
        print(f"工单 {ticket.id} 处理完成")
        print(f"{'='*60}")
        print(f"最终状态: {ticket.status}")
        print(f"处理结果:\n{ticket.response}")
        
        return ticket

def main():
    print("="*60)
    print("企业级多 Agent 全链路智能工单自动化系统 - 演示")
    print("="*60)
    print()
    
    orchestrator = MultiAgentOrchestrator()
    
    example_queries = [
        "我的账号登录不进去，一直显示密码错误，但我确定密码是对的",
        "我们公司想了解一下你们的企业版价格套餐",
        "产品的新功能有bug，导致数据导出失败"
    ]
    
    print("示例查询：")
    for i, query in enumerate(example_queries, 1):
        print(f"{i}. {query}")
    print()
    
    while True:
        user_input = input("\n请输入用户咨询（输入 'quit' 退出，或选择示例编号）：").strip()
        
        if user_input.lower() in ["quit", "exit", "退出"]:
            print("再见！")
            break
        
        if user_input.isdigit() and 1 <= int(user_input) <= len(example_queries):
            query = example_queries[int(user_input) - 1]
        else:
            query = user_input
        
        if not query:
            continue
        
        orchestrator.process_ticket(query)

if __name__ == "__main__":
    main()
