from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from database import get_collection
from embedding_api import get_embeddings
from llm_api import generate_answer
# 这里把原来的 search_db 换成我们新写的混合检索
from hybrid_retriever import hybrid_search

app = FastAPI(title="我的专属 RAG 问答系统")
collection = get_collection()


class ChatRequest(BaseModel):
    question: str


@app.post("/rag_chat")
def rag_chat(request: ChatRequest):
    try:
        question = request.question

        # 1. 查询改写
        rewrite_prompt = f"请将以下用户问题改写成适合搜索引擎检索的关键词，去掉代词。只输出改写后的短句，不要包含任何解释。原问题：{question}"
        search_keyword = generate_answer(rewrite_prompt)

        # 2. 算向量
        q_vec = get_embeddings([search_keyword])[0]

        # 3. 👇 使用混合检索！
        context = hybrid_search(collection, search_keyword, q_vec, top_k=3)

        # 4. 拼装 Prompt
        prompt = f"请严格根据以下背景知识回答用户问题。\n背景知识：{context}\n用户问题：{question}"

        # 5. 生成
        answer = generate_answer(prompt)

        return {
            "status": "success",
            "original_question": question,
            "rewritten_keyword": search_keyword,
            "retrieved_context": context,
            "answer": answer
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run("api:app", host="127.0.0.1", port=8000, reload=True)