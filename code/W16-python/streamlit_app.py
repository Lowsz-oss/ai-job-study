import streamlit as st
import re

#页面配置
st.set_page_config(page_title="企业RAG知识库",layout="wide")
st.title("企业级RAG知识库问答")
st.caption("基于混合检索+大模型，支持多PDF溯源")

#【重要】用cache_resource缓存ask_rag的导入，避免每次交互都重新建库
@st.cache_resource
def load_rag():
    from PDF_dir_RAG_main import ask_rag
    return ask_rag

ask_rag=load_rag()

#初始化聊天历史
if "messages" not in st.session_state:
    st.session_state.messages=[]

#显示历史消息
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        #显示前去掉[s1]这类引用标记，只保留正文
        clean_content = re.sub(r"\[S\d+\]", "", msg["content"])
        st.write(clean_content)
        #来源单独显示在回答下面
        if msg.get("sources"):
            st.caption("参考来源:" + "; ".join(msg["sources"]))

if not st.session_state.messages:
    st.info(
        "您好，我是企业制度问答助手。\n\n"
        "请直接提问公司制度相关问题。例如：\n"
        "- 年假有几天？\n"
        "- 请假怎么申请？\n"
        "- 出差住宿标准是多少？\n"
        "- 报销超过30天还能报销吗？"
    )

#用户输入

if user_input :=st.chat_input("请输入问题，例如：年假有几天？"):
    #存用户消息先存再显示
    st.session_state.messages.append({"role":"user","content":user_input})
    with st.chat_message("user"):
        st.write(user_input)

    #【闲聊拦截】常见寒暄不走RAG，直接给引导
    chat_words = ["你好", "您好", "你是谁", "你可以干嘛", "你可以干什么", "你能做什么", "你能为我做什么", "在吗", "hello", "hi"]
    if any(w in user_input.lower() for w in chat_words):
        answer="您好！我是企业制度问答助手，请直接提问公司制度相关问题，例如：年假有几天、请假需要提前几天、报销标准是什么。"
        sources=[]
    else:
        #【正常问答】调主文件的ask_rag,返回（回答，来源列表）
        with st.spinner("正在检索并生成回答..."):
            answer,sources=ask_rag(user_input)

            #【兜底】sources为空说明没检索到有效来源
            #不暴露不知道，统一引导用户问制度范围
            if not sources:
                answer="当前知识库中没有找到与您相关的制度内容。您可以询问年假、请假、报销、考勤等公司制度问题。"


    #去掉回答里的[s1][s2]标记，避免页面显示内部编号
    clean_answer = re.sub(r"\[S\d+\]", "", answer)
    clean_answer=clean_answer.replace("不知道","当前知识库未收录该内容")


    with st.chat_message("assistant"):
        st.write(clean_answer)
        #有来源显示来源，无来源明确写无
        if sources:
            st.caption("参考来源：" + "；".join(sources))
        else:
            st.caption("参考来源：无")

    #存助手消息时也存去掉标记后的文本，防止刷新后标记又出现
    st.session_state.messages.append({
        "role": "assistant",
        "content": clean_answer,
        "sources": sources
    })