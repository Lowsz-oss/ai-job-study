import os
import jieba
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings,ChatOpenAI
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFDirectoryLoader#表示读取多个PDF文件(读取文件夹)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
import re   #用正则解析S1
import streamlit as st  #【云端兼容】部署到Streamlit Cloud时，用st.secrets读取密钥

#【云端路径】用当前文件所在目录拼pdfs路径，避免云端工作目录是仓库根导致找不到PDF
BASE_DIR=os.path.dirname(os.path.abspath(__file__))

#=================1，配置模型==================
load_dotenv()

#本地优先读.env;云端没有.nv就读st.secrets
api_key=os.getenv("DASHSCOPE_API_KEY")
if not api_key:
    api_key=st.secrets["DASHSCOPE_API_KEY"]

embeddings=OpenAIEmbeddings(
    model="text-embedding-v2",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=api_key,
    check_embedding_ctx_length=False,
    chunk_size=10
)

llm=ChatOpenAI(
    model="qwen3.7-flash",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=api_key,
    temperature=0.1
)

#====================2，读取文件夹下所有的PDF并切换==================
#用BASE_DIR拼pdfs，本地和云端都能定位
pdf_dir=os.path.join(BASE_DIR,"pdfs")

#【改动2】：用PyPDFDirectoryLoader读整个文件夹
loader=PyPDFDirectoryLoader(pdf_dir)
pages=loader.load()

#切块
text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=80,
    separators=["\n第", "\n", "。", " "]
)
chunks=text_splitter.split_documents(pages)

#=================3，建Chroma和BM25===================
#注意：换了新数据，persist_directory换个新名字，避免和昨天的旧库混用
vectorstore=Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=".chroma_pdf_dir_db"
)
vector_retriever=vectorstore.as_retriever(search_kwargs={"k":10})

def chinese_tokenizer(text):
    return list(jieba.cut(text))

bm25_retriever=BM25Retriever.from_documents(
    chunks,
    k=10,
    preprocess_func=chinese_tokenizer
)

ensemble_retriever=EnsembleRetriever(
    retrievers=[bm25_retriever,vector_retriever],
    weights=[0.5,0.5]
)


#==================函数化：把一次问答包成函数=============
def ask_rag(question):
    #用混合检索器，找出跟问题最相关的前k块资料）k前面已经设好）
    results=ensemble_retriever.invoke(question)
    context=""  #用来把多块资料拼成一段话
    sources=[]  #用来装来源文件+页码，后面去重

    #只拼前3块进context，防止太乱


    for i, doc in enumerate(results[:8], start=1):
        content = doc.page_content
        source_name=os.path.basename(doc.metadata['source'])
        page_label = doc.metadata['page_label']
        context += f"【资料{i}】\n内容：{content}\n来源：{source_name}，第{page_label}页\n\n"

    prompt = (
        f"你是企业问答助手。请严格根据以下资料回答，资料里没有就说不知道。\n"
        f"{context}\n"
        f"【用户问题】：{question}\n"
        f"请在引用资料的地方标注来源编号，如[S1]、[S3];不要写文件名和页码。"
    )

    response = llm.invoke(prompt)
    answer = response.content

    #解析回答里的[S1]、[S3]这类标记
    cited_nums=set(int(x) for x in re.findall(r"\[S(\d+)\]",answer))

    #只把被引用的编号映射回来源
    for n in cited_nums:
        idx=n-1
        if 0 <=idx<len(results[:8]):
            doc=results[idx]
            src_item=f"{os.path.basename(doc.metadata['source'])}，第{doc.metadata['page_label']}页"
            if src_item not in sources:
                sources.append(src_item)
    return answer, sources
    
#=================测试==================
if __name__=="__main__":
    query="公司股票代码是多少？"
    answer,sources=ask_rag(query)   #接收两个返回值
    print(answer)   #回答
    print(sources)  #来源列表