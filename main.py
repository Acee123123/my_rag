# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
from fastapi import FastAPI,Query
from pydantic import BaseModel
from routers import news
app = FastAPI()
# @app.get("/")
# async def root():
#     return {"message": "Hello World"}
class WeatherRequest(BaseModel):
    city: str
@app.post("/weather")
async def ger_weather(body: WeatherRequest):
    return {"city":body.city,
            "temperature":"26℃",
            "weather":"晴转多云"}


# def print_hi(name):
#     # 在下面的代码行中使用断点来调试脚本。
#     print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。

# app.include_router(news.router)

# 按装订区域中的绿色按钮以运行脚本。


# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
