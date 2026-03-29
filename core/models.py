# core/models.py
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    # İLİŞKİ: Bir kullanıcının birden fazla post'u olabilir
    # lazy="selectin" ayarı, asenkron yapıda verileri çekerken hayat kurtarır.
    posts = relationship("Post", back_populates="owner", lazy="selectin")


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(String)

    # İLİŞKİ: Bu post kimin? (Foreign Key ile User tablosuna bağlıyoruz)
    owner_id = Column(Integer, ForeignKey("users.id"))

    # Post'un sahibi olan kullanıcı objesi
    owner = relationship("User", back_populates="posts")