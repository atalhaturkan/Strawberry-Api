# gql_api/types.py
import strawberry
from typing import List

# --- POST TİPLERİ ---
@strawberry.type
class PostType:
    id: int
    title: str
    content: str
    owner_id: int

@strawberry.input
class CreatePostInput:
    title: str
    content: str
    owner_id: int  # Hangi kullanıcı bu post'u atıyor?


# --- USER TİPLERİ ---
@strawberry.type
class UserType:
    id: int
    username: str
    email: str
    # İLİŞKİ: GraphQL'de bir kullanıcının post'larını liste olarak tanımlıyoruz
    posts: List[PostType]

@strawberry.input
class CreateUserInput:
    username: str
    email: str
    password: str