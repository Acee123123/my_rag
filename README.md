# My-Native-RAG

这是一个不依赖重型框架（如 LangChain），基于原生 Python 从零手写实现的轻量级 RAG（检索增强生成）智能问答系统。

## 🛠️ 技术栈
- Web框架：FastAPI
- 向量化模型：智谱 AI (embedding-3)
- 大语言模型：DeepSeek (deepseek-chat)
- 向量数据库：ChromaDB
- 检索算法：向量语义 + BM25 混合检索

## ✨ 核心特性
1. **文档解析与清洗**：支持 PDF/TXT 解析，使用正则表达式剔除乱码（如条形码数字），保证数据干净。
2. **查询改写 (Query Rewriting)**：调用大模型提前改写用户问题，去口语化，大幅提升检索召回率。
3. **混合检索 (Hybrid Search)**：向量抓语义 + BM25 抓精确关键词，合并去重。
4. **接口封装**：基于 FastAPI 提供 RESTful 接口，支持 Swagger UI 交互。

## 🚀 如何本地运行
1. 克隆代码并安装依赖：
   `pip install fastapi uvicorn openai zhipuai chromadb pypdf rank_bm25 jieba`
2. 在 `my_rag/config.py` 中填入你申请的 API Key。
3. 运行 `python main.py` 离线构建数据库。
4. 运行 `python api.py` 启动 Web 服务。
5. 访问 `http://127.0.0.1:8000/docs` 进行测试。