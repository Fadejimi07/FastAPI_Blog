import shutil
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session
from db.database import get_db
from routers.schemas import PostBase, PostDisplay
from db import db_post
import string
import random

router = APIRouter(
    prefix="/posts",
    tags=["posts"],
)


@router.post("/")
def create_post(request: PostBase, db: Session = Depends(get_db)):
    """
    Create a new post with the provided details.
    """
    return db_post.create(db, request)


@router.get("/")
def get_all_posts(db: Session = Depends(get_db)):
    """
    Retrieve all posts from the database.
    """
    return db_post.get_all(db)


@router.get("/{post_id}", response_model=PostDisplay)
def get_post(post_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific post by its ID.
    """
    post = db_post.get_post(db, post_id)
    if not post:
        return {"error": "Post not found"}
    return post


@router.delete("/{post_id}")
def delete_post(post_id: int, db: Session = Depends(get_db)):
    """
    Delete a specific post by its ID.
    """
    return db_post.delete_post(db, post_id)


@router.post("/upload")
def upload_image(image: UploadFile = File(...)):
    if not image.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="No file provided"
        )
    letter = string.ascii_letters
    random_string = "".join(random.choice(letter) for i in range(10))
    new = f"_{random_string}."
    filename = new.join(image.filename.rsplit(".", 1))
    path = f"images/{filename}"

    with open(path, "w+b") as f:
        shutil.copyfileobj(image.file, f)

    return {
        "filename": filename,
        "path": path,
        "message": "Image uploaded successfully",
    }
