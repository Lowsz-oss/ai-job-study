# 🤖 企业级 AI 数据管家 (AI Data Agent)

👉 **[点击这里在线体验我的 AI 数据管家](https://ai-job-study-dn6eeuwmp6jm2dn4happdge.streamlit.app)**

> 💡 本项目是一个基于大语言模型（LLM）Function Calling 技术构建的智能数据库交互系统。用户无需编写任何 SQL 语句，只需通过自然语言对话，即可完成对员工数据库的查询、新增、修改与删除操作，实现了“自然语言即代码”的智能交互体验。

## ✨ 核心功能亮点

- **自然语言交互**：像和 HR 聊天一样查询数据。例如输入：“帮我查一下公司一共有几个部门以及他们的薪资和入职时间。”
- **智能工具调用 (Function Calling)**：大模型会根据用户意图，自动分析并调用底层的 Python 函数（查、增、改、删），实现自然语言到代码执行的闭环。
- **🔒 防注入安全设计**：坚决拒绝大模型直接执行整句高危 SQL（如 `DELETE`）。针对修改和删除操作，采用“模型提取实体参数 + 后端代码使用 `?` 占位符参数化传参”的机制，彻底杜绝 SQL 注入与误删全表的风险。
- **自动初始化防呆**：程序首次启动或云端空库状态下，会自动建表并注入测试数据，确保演示环境随时可用。
- **Web 端可视化**：使用 Streamlit 搭建实时对话界面，支持多轮上下文记忆。

## 🛠️ 技术栈

- **语言**：Python 3.10+
- **大模型**：通义千问 (qwen3.7-flash) / OpenAI SDK (兼容模式)
- **框架/库**：Streamlit (Web 前端), OpenAI SDK, SQLite3 (本地数据库)
- **部署与安全**：Streamlit Cloud, `.env` 环境变量管理, `secrets` 云端密钥配置


## ⚙️ 架构设计思路

1. **用户输入**：在 Web 界面输入自然语言指令。
2. **意图识别**：后端将对话历史与 `tools`（工具说明书）打包发给大模型。
3. **模型决策**：大模型判断需调用的工具（如 `update_employee_data`），返回 `tool_calls` 及提取好的参数（如 `name="张三"`, `new_salary=20000`）。
4. **安全执行**：后端拦截参数，执行本地 SQLite 安全查询/更新操作。
5. **结果总结**：将数据库执行结果包装为 `role: "tool"` 的消息再次喂给大模型，由大模型生成最终的自然语言回复（如 Markdown 表格）展示给用户。

## 📸 运行截图

![AI数据管家演示截图](demo.png)

## 🚀 本地运行指南

1. **克隆项目并进入目录**
   ```bash
   git clone https://github.com/Lowsz-oss/ai-job-study.git
   cd code/W14-python
   ```
2.**安装依赖**
```bash
pip install -r requirements.txt
```
3.**配置环境变量**
在根目录新建` .env 文件`，填入你的大模型 API Key：
```text
DASHSCOPE_API_KEY=sk-你的真实密钥
```
4.**启动 Web 应用**
```bash
streamlit run main.py
```
## 想修改/扩展项目

### 换模型
改`client.chat.completions.create`里的`model`参数（注意有两处需要换。）

### 新增一个工具
需要改三处：
- 写一个本地函数。
- 给`tools`工具说明里面说明。
- 在`if function_name == ...`加一个分支，来调用函数。