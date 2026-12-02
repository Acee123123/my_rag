from pypdf import PdfReader
import re


def load_and_split(file_path, chunk_size=300):
    text = ""
    if file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted

    print(f"【排查1】PDF 提取到的原始文本长度: {len(text)} 个字符")
    if len(text) == 0:
        return []

    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\d{10,}', '', text)
    text = re.sub(r'[-=_]{2,}', '', text)

    print(f"【排查2】正则清洗后的文本长度: {len(text)} 个字符")
    if len(text) == 0:
        return []

    paragraphs = text.split("。")
    chunks = []
    current_chunk = ""
    for p in paragraphs:
        p = p.strip()
        if not p:
            continue
        p = p + "。"
        if len(current_chunk) + len(p) < chunk_size:
            current_chunk += p
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = p

    if current_chunk:
        chunks.append(current_chunk.strip())

    print(f"【排查3】最终切分出来的文本块数量: {len(chunks)}")
    return chunks