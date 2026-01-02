from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from typing import Optional, List
from models import Post
import storage.storage as storage
import os, shutil

post_router = APIRouter(prefix="/posts", tags=["Posts"])

@post_router.post("/", response_model=Post)
def create_post(
    username: str = Form(...),
    title: str = Form(...),
    content: str = Form(...),
    image: Optional[UploadFile] = File(None)
):
    if username not in storage.users:
        raise HTTPException(status_code=404, detail="User not found")

    image_filename = None
    if image:
        image_filename = f"{storage.post_id_counter}_{image.filename}"
        path = os.path.join(storage.UPLOAD_DIR, image_filename)
        with open(path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)

    post = Post(
        id=storage.post_id_counter,
        username=username,
        title=title,
        content=content,
        image_filename=image_filename
    )

    storage.posts.append(post)
    storage.post_id_counter += 1
    return post


@post_router.get("/", response_model=List[Post])
def list_posts():
    return storage.posts


@post_router.get("/user/{username}", response_model=List[Post])
def get_user_posts(username: str):
    if username not in storage.users:
        raise HTTPException(status_code=404, detail="User not found")
    return [p for p in storage.posts if p.username == username]


@post_router.post("/{post_id}/like")
def like_post(post_id: int):
    for post in storage.posts:
        if post.id == post_id:
            post.likes += 1
            return {"likes": post.likes}
    raise HTTPException(status_code=404, detail="Post not found")
