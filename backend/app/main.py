from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router

'''
main.py 只做一件事：汇总所有路由
app = 整个应用
router = 应用里的一个模块 / 文件夹
'''

app = FastAPI(title='AI Agent API')
app.include_router(router)

# 👇 加上这一段，解决所有跨域问题
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)