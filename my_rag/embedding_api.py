from zhipuai import ZhipuAI
from config import ZHIPU_API_KEY

client = ZhipuAI(api_key=ZHIPU_API_KEY)

def get_embeddings(texts: list[str]) -> list[list[float]]:
    """把文本列表变成向量列表（自动分批，避免单次超过64条的限制）"""
    all_embeddings = []
    batch_size = 64

    for i in range(0, len(texts), batch_size):
        batch = texts[i:i + batch_size]
        # 单条文本超长时做安全截断（约1500字，按中文1.5-1.7 token/字估算，安全低于3072 token）
        safe_batch = [t[:1500] for t in batch]

        response = client.embeddings.create(
            model="embedding-3",
            input=safe_batch
        )
        sorted_data = sorted(response.data, key=lambda x: x.index)
        all_embeddings.extend([item.embedding for item in sorted_data])

    return all_embeddings