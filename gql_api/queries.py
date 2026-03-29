# gql_api/queries.py
import strawberry
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import User
from gql_api.types import UserType, PostType


@strawberry.type
class Query:
    @strawberry.field
    async def get_users(self, info: strawberry.Info) -> List[UserType]:
        db: AsyncSession = info.context["db"]
        result = await db.execute(select(User))
        users_db = result.scalars().all()

        # Kullanıcıları dönerken, her kullanıcının 'posts' ilişkisini de PostType listesine çeviriyoruz
        return [
            UserType(
                id=user.id,
                username=user.username,
                email=user.email,
                posts=[PostType(id=p.id, title=p.title, content=p.content, owner_id=p.owner_id) for p in user.posts]
            )
            for user in users_db
        ]

    @strawberry.field
    async def get_user_by_id(self, info: strawberry.Info, id: int) -> Optional[UserType]:
        db: AsyncSession = info.context["db"]
        result = await db.execute(select(User).where(User.id == id))
        user_db = result.scalars().first()

        if user_db:
            return UserType(
                id=user_db.id,
                username=user_db.username,
                email=user_db.email,
                # Tekil kullanıcı için de gönderilerini ekliyoruz
                posts=[PostType(id=p.id, title=p.title, content=p.content, owner_id=p.owner_id) for p in user_db.posts]
            )
        return None

    @strawberry.field
    def hello(self) -> str:
        return "Sorgular başarıyla çalışıyor! 🍓"