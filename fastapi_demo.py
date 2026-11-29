from fastapi import FastAPI,Path,Query
from pydantic import BaseModel

# 创建 FastAPI 应用实例
app = FastAPI(title="我的第一个 FastAPI")


class Item(BaseModel):
    name: str
    price: float


# 定义一个 GET 接口
@app.get("/")
async def read_root():
    return {"message": "Hello FastAPI"}

@app.get("/book/{user_id}")
async def get_book(user_id: int = Path(...,gt=0,lt=101,description="id取值范围1-100")):
    return {"id":user_id, "title":f"{user_id}是我的用户名"}

@app.get("/news/news_list")
async def get_news_list(skip: int = Query(0,description="跳过的记录数",lt=100),
                        limit: int = Query(10,description="跳过的记录数")):
    return {"skip":skip,"limit":limit}
@app.get("/library/books")
async def get_books(sorts: int = Query(5,description="请输入图书分类(5-255)",lt=255),
                        price: int = Query(50,description="图书价格（50-100）",lt=100)):
    return {"sorts":sorts,"price":price}

# 在 PyCharm 里点绿色运行按钮时，用当前虚拟环境启动服务
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("fastapi_demo:app", host="127.0.0.1", port=8000)
