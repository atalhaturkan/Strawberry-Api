# gql_api/mutations.py
import strawberry
from sqlalchemy.ext.asyncio import AsyncSession
from core.models import User, Post
from gql_api.types import UserType, CreateUserInput, PostType, CreatePostInput


@strawberry.type
class Mutation:
    @strawberry.mutation
    async def create_user(self, data: CreateUserInput, info: strawberry.Info) -> UserType:
        db: AsyncSession = info.context["db"]
        new_user = User(username=data.username, email=data.email, password=data.password)
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
        # İlişki boş olduğu için boş liste dönüyoruz
        return UserType(id=new_user.id, username=new_user.username, email=new_user.email, posts=[])

    # --- YENİ EKLENEN KISIM: Post Oluşturma Mutasyonu ---
    @strawberry.mutation
    async def create_post(self, data: CreatePostInput, info: strawberry.Info) -> PostType:
        db: AsyncSession = info.context["db"]

        new_post = Post(title=data.title, content=data.content, owner_id=data.owner_id)
        db.add(new_post)
        await db.commit()
        await db.refresh(new_post)

        return PostType(
            id=new_post.id,
            title=new_post.title,
            content=new_post.content,
            owner_id=new_post.owner_id
        )