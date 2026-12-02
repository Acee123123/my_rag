# main.py
from embedding_api import get_embeddings
from database import get_collection, add_to_db, search_db
from llm_api import generate_answer
from document_loader import load_and_split


def main():
    # 1. 获取数据库
    collection = get_collection()

    # 2. 模拟离线建库（如果库里没东西才存，避免重复运行报错）
    if collection.count() == 0:
        print("首次运行，正在初始化知识库...")
        texts = load_and_split("某文件路径！！！！！！！！！！！！！！！！")
        print(f"【排查】成功从 PDF 切分出 {len(texts)} 个文本块！")
        if len(texts) == 0:
            print("❌ 报错：切分出的文本为 0！请检查 document_loader.py 里的清洗逻辑是不是把文字删光了，或者 PDF 是不是图片！")
            exit()
        ids = [f"id_{i}" for i in range(len(texts))]

        # 调用工具算向量，调用工具存库
        embeddings = get_embeddings(texts)
        add_to_db(collection, texts, embeddings, ids)
        print("知识库初始化完成！\n")

    # 3. 在线问答
    question = "我文章的关键词主要都有什么？"
    print(f"用户提问: {question}")
    print(f"正在进行查询改写")
    # 在算向量前加上这段
    rewrite_prompt = f"请将以下问题改写成适合搜索的关键词，不要包含代词。原问题：{question}"
    search_keyword = generate_answer(rewrite_prompt)
    # 然后用 search_keyword 去算向量并检索
    print(f"改写后的检索词：: {search_keyword}")


    # 第一步：算问题的向量
    question_vector = get_embeddings([search_keyword])[0]

    # 第二步：去库里查
    context = search_db(collection, question_vector,n_results=3)
    print(f"【检索到的背景知识】: \n{context}\n")

    # 第三步：拼 Prompt
    prompt = f"""你是一个智能助手。请严格根据以下背景知识回答用户问题。
    如果背景知识中缺少必要信息，请引导用户补充提供，不要编造。
    背景知识：{context}
    用户问题：{question}
    """

    # 第四步：让大模型生成
    print("【正在请求大模型生成回答...】")
    answer = generate_answer(prompt)

    print(f"【大模型的最终回答】:\n{answer}")


if __name__ == "__main__":
    main()