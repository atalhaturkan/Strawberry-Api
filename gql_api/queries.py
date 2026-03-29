# gql_api/queries.py
import strawberry
from typing import List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

# Kendi yazdığımız modüller
from core.models import User
from gql_api.types import UserType


@strawberry.type
class Query:
    # 1. Tüm kullanıcıları getiren sorgu
    @strawberry.field
    async def get_users(self, info: strawberry.Info) -> List[UserType]:
        db: AsyncSession = info.context["db"]

        # SQLAlchemy ile "SELECT * FROM users" işleminin asenkron hali
        result = await db.execute(select(User))
        users_db = result.scalars().all()

        # Veritabanı objelerini, GraphQL'in anlayacağı UserType formatına çeviriyoruz
        return [
            UserType(id=user.id, username=user.username, email=user.email)
            for user in users_db
        ]

    # main.py'deki test sorgumuzu da buraya taşıyalım ki her şey düzenli olsun
    @strawberry.field
    def hello(self) -> str:
        return "Sorgular başarıyla çalışıyor! 🍓"