# 企业版RAG问答知识小助手

👉 **[在线体验](https://ai-job-study-wf3vfjjr3gbnudhxffikxn.streamlit.app/**)

> 💡 **一句话简介**：本项目是一个基于 PDF 制度文件与混合检索构建的企业专属 RAG 问答助手。用户无需逐页翻找公司规章制度，直接提问即可获取带来源页码的答案。。

---

## ✨ 核心功能

- **多PDF知识库**：读取`pdfs/`文件夹下多份制度PDF，自动切块、向量化、入库。
- **混合检索**：Chroma向量检索+BM25关键词检索（jieba中文分词），权重0.5/0.5
- **引用溯源**：回答中用`[S1]`标记引用资料，代码正则解析后返回实际引用的PDF文件名和页码；页面展示时去掉内部标记。
- **防幻觉与兜底**：Prompt严格约束“资料里没有就说不知道”；检索无来源时统一引导，不暴露内部“不知道”。
- **闲聊拦截**：常见寒暄直接回复引导语，不走RAG。
- **评测集**：20题覆盖单文档事实、复合问题、跨文档、边界条件，当前通过率[20/20]


## 🛠️ 技术栈

- **语言**：Python 3.12
- **框架**：LangChain
- **向量库**：Chroma
- **关键词检索**：BM25+jieba
- **向量模型**：text-embedding-v2（阿里云百炼兼容OpenAI接口）
- **大模型**：qwen3.7-flash
- **前端**：Streamlit
- **部署**：Streamlit Cloud

## ⚙️ 架构设计思路

1. **文档入库**：`PyPDFDirectoryLoader`读取`pdfs/`下所有PDF ->`RecursiveCharacterTextSplitter`切块（`chunk_size=300,chunk_overlap=80`）->存入Chroma，同时建BM25检索器。
2. **混合检索**：`EnsembleRetriever`合并向量检索与BM25，权重`[0.5,0.5]`，取前5块。
3. **拼装 Prompt**：按`【资料1】...【资料5】`拼进Prompt，要求模型严格依据资料回答，并用`[S1]`标注引用
4. **生成回答**：调用通义千问生成答案。
5. **来源解析**：代码用正则解析代码用正则`r"\[S(\d+)\]"`解析`[S1]`这类标记，映射回对应资料的`source`和`page_label`，去重后返回来源列表。
6. **网页展示**：Streamlit层拦截闲聊；其余走`ask_rag`;无来源时统一引导；显示前去掉`[S1]`。

## 📸 运行截图
![单问题截图](RAG知识库.png)

![复合问题截图](RAG知识库1.png)

## 🚀 本地运行指南


1. **克隆项目并进入目录**
   ```bash
   git clone https://github.com/Lowsz-oss/ai-job-study.git
   cd code/W16-python
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **配置环境变量**
   在根目录新建 `.env` 文件，填入：
   ```text
   DASHSCOPE_API_KEY=sk-你的真实密钥
   ```

4. **准备 PDF 知识库**
   把 PDF 文件放入 `pdfs/` 文件夹。

5. **启动 Web 应用**
   ```bash
   streamlit run streamlit_app.py
   ```