from routers.schemas import PostBase
from sqlalchemy.orm.session import Session
import datetime
from db.models import DbPost
from fastapi import HTTPException, status


def create(db: Session, request: PostBase):
    new_post = DbPost(
        image_url=request.image_url,
        title=request.title,
        content=request.content,
        creator=request.creator,
        timestamp=datetime.datetime.utcnow(),
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


def get_all(db: Session):
    posts = db.query(DbPost).all()
    return posts


def get_post(db: Session, post_id: int):
    post = db.query(DbPost).filter(DbPost.id == post_id).first()
    if not post:
        return None
    return post


def delete_post(db: Session, post_id: int):
    post = db.query(DbPost).filter(DbPost.id == post_id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
        )
    db.delete(post)
    db.commit()
    return 'ok'
