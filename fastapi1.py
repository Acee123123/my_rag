from pydantic import BaseModel,Field
from fastapi import FastAPI,Depends,Query

app = FastAPI()
#
@app. get ("/")
async def root():
    return {"message": "Hello World"}

class New_book(BaseModel):
    book_name: str
    author_name: str
    community : str
    price : float

@app.post("/newbook")
async def newbook(newbook: New_book):
    return {"data": newbook}
#
#
# # class User(BaseModel):
# #     user_name: str = Field(default="张三",min_length=2,max_length=10,description="用户名长度要求2-10个字")
# #     password: str = Field(default="张三",min_length=2,max_length=10,description="用户名长度要求2-10个字")
# # @app.post("/register")
# # async def register(user:User):
# #     return user


# async def common_parameters(skip: int = Query(0, ge=0),
#                             limit: int = Query(10, le=60)):
#     return { "skip": skip, "limit": limit }
#
# @app.get("/news/news_list")
# async def get_news_list(commons= Depends (common_parameters)):
#     return commons
#
# @app.get("/user/user_list")
# async def get_user_list(commons= Depends (common_parameters)):
#     return commons

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("fastapi_demo:app", host="127.0.0.1", port=8000)