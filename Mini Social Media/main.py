from fastapi import FastAPI
from routes.users import user_router
from routes.posts import post_router

app = FastAPI(title="Mini Social Media API")

app.include_router(user_router)
app.include_router(post_router)
