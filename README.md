# 🚀 企业级多 Agent 智能工单系统 - DeepSeek 项目

这是一个完整的 DeepSeek AI 应用演示项目，包含简单对话助手和企业级多 Agent 工单系统。

---

## 📁 项目文件说明

| 文件名 | 说明 |
|--------|------|
| **申请话术.md** | 16亿 Tokens 申请文档（已填充你的真实项目数据） |
| **multi_agent_system.py** | 核心 - 多 Agent 工单系统演示 |
| **mimo_client.py** | DeepSeek 简单对话助手 |
| **config.py** | 配置文件 |
| **requirements.txt** | Python 依赖包 |
| **.env** | ⚠️ 环境配置（需要填入你的 API Key） |
| **.env.example** | 环境配置模板 |
| **安装依赖.bat** | 🖱️ 双击自动安装依赖 |
| **启动简单对话助手.bat** | 🖱️ 双击启动简单对话 |
| **启动多Agent工单系统.bat** | 🖱️ 双击启动工单系统 |

---

## 🛠️ 快速开始（3步搞定）

### 第一步：安装依赖

**方法一（推荐）：**
直接双击 `安装依赖.bat`

**方法二：**
打开命令行，输入：
```bash
pip install -r requirements.txt
```

---

### 第二步：配置 DeepSeek API 密钥（重要！）

1. 用记事本打开 `.env` 文件
2. 把第一行改成你的 DeepSeek API Key：

```
API_KEY=sk-xxxxxxxxxxxxxxxxx  ← 这里填你的API Key
API_URL=https://api.deepseek.com/v1
MODEL_NAME=deepseek-chat
MAX_TOKENS=2048
TEMPERATURE=0.7
```

**如何获取 API Key？**
去 DeepSeek 官网（platform.deepseek.com）注册账号，在 API Keys 页面创建新 Key。

---

### 第三步：运行程序

#### 选择一：多 Agent 工单系统演示（推荐）
**直接双击 `启动多Agent工单系统.bat`**

这个演示会展示5个专业 Agent 如何协作处理工单：
1. 意图识别 Agent - 分析用户问题
2. RAG 检索 Agent - 查找企业知识库
3. 工单生成 Agent - 自动创建工单
4. 跨部门调度 Agent - 协调多部门
5. 闭环验证 Agent - 跟进回访

#### 选择二：简单对话助手
**直接双击 `启动简单对话助手.bat`**

这是一个简单的多轮对话机器人，支持流式输出。

---

## 💡 使用示例

### 多 Agent 工单系统运行效果

运行后会显示示例查询，你可以：
- 输入数字 `1-3` 选择示例
- 或直接输入你自己的问题

如果配置了 API Key，就会真实调用 DeepSeek AI 进行处理！

---

## 📊 项目背景（用于申请 Tokens）

你的项目已经非常棒了！
- ✅ 已落地 32 家企业
- ✅ 日均处理工单 5600+
- ✅ 处理时效从 4.3 小时 → 11 分钟
- ✅ 人工干预率从 87% → 16%
- ✅ 效率提升 79%

详见 `申请话术.md` 文档，已填好所有数据！

---

## ❓ 常见问题

**Q: 没有 API 密钥能运行吗？**
A: 可以！程序会提示你需要配置 API Key。

**Q: Python 没安装怎么办？**
A: 先去 python.org 下载安装 Python 3.8+

**Q: 如何编辑申请话术？**
A: 用记事本打开 `申请话术.md`，填入你的团队名称、联系方式即可。

**Q: API 调用失败怎么办？**
A: 检查 .env 文件中的 API Key 是否正确，确保账户有余额。

---

## 🎯 项目架构

```
multi_agent_system.py
├── IntentRecognitionAgent (意图识别)
├── RAGRetrievalAgent (知识库检索)
├── TicketGenerationAgent (工单生成)
├── DepartmentDispatchAgent (跨部门调度)
└── ClosedLoopAgent (闭环验证)
```

---

## ⚙️ 配置说明

在 `.env` 文件中可以调整：
- `MODEL_NAME`: 模型名称，默认 `deepseek-chat`，也可以用 `deepseek-coder`
- `MAX_TOKENS`: 最大输出 token 数
- `TEMPERATURE`: 温度参数（0-1），越小越确定，越大越创新

---

祝你使用愉快！🎉
