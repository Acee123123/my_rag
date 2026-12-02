import jieba
from rank_bm25 import BM25Okapi
from database import get_all_docs, search_db


def hybrid_search(collection, query_text, query_vector, top_k=3):
    """
    混合检索：向量检索 + BM25 检索，结果合并去重
    """
    # ==========================================
    # 1. 向量检索（语义）
    # ==========================================
    # 我们用前面的 search_db 拿向量结果
    vec_context_str = search_db(collection, query_vector, n_results=top_k)
    # 把拼起来的字符串重新拆成列表
    vec_results = vec_context_str.split("\n") if vec_context_str else []

    # ==========================================
    # 2. BM25 检索（关键词）
    # ==========================================
    all_docs, all_ids = get_all_docs(collection)
    if not all_docs:
        return vec_results  # 如果库是空的，直接返回向量结果

    # 把库里的所有文本用 jieba 切词
    tokenized_corpus = [list(jieba.cut(doc)) for doc in all_docs]
    bm25 = BM25Okapi(tokenized_corpus)

    # 把用户问题也切词并打分
    tokenized_query = list(jieba.cut(query_text))
    bm25_scores = bm25.get_scores(tokenized_query)

    # 按分数从高到低排序，取前 top_k 个
    top_n_indices = sorted(range(len(bm25_scores)), key=lambda i: bm25_scores[i], reverse=True)[:top_k]
    bm25_results = [all_docs[i] for i in top_n_indices]

    # ==========================================
    # 3. 融合去重
    # ==========================================
    # （真实工业界可能会用 RRF 算法算权重，但对新手来说，直接合并给大模型已经足够强大了）
    final_results = list(set(vec_results + bm25_results))

    # 过滤掉太短的碎渣
    final_results = [text for text in final_results if len(text.strip()) > 10]

    # 拼成一个长字符串返回
    return "\n\n---\n\n".join(final_results)