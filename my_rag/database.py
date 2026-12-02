# database.py
import chromadb
import os

# 数据保存在当前目录的 chroma_db 文件夹下
DB_PATH = os.path.join(os.path.dirname(__file__), "chroma_db")
client = chromadb.PersistentClient(path=DB_PATH)

def get_collection():
    # 获取或创建集合
    return client.get_or_create_collection(name="knowledge_base")

def add_to_db(collection, texts, embeddings, ids):
    """存入数据库"""
    collection.add(
        documents=texts,
        embeddings=embeddings,
        ids=ids
    )

def search_db(collection, query_vector, n_results=3):
    """去数据库里搜索"""
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=n_results
    )
    # 直接返回最相关的文本内容
    documents = results['documents'][0]
    return "\n".join(documents)
def get_all_docs(collection):
    """获取数据库里的所有文档和ID，用于建立 BM25 索引"""
    # Chroma 提取全量数据的方法
    results = collection.get()
    return results['documents'], results['ids']