# gql_api/mutations.py
import strawberry
from sqlalchemy.ext.asyncio import AsyncSession
from core.models import User
from gql_api.types import UserType, CreateUserInput

@strawberry.type
class Mutation:
    @strawberry.mutation
    async def create_user(self, data: CreateUserInput, info: strawberry.Info) -> UserType:
        # FastAPI'den gelen veritabanı oturumunu (session) alıyoruz
        db: AsyncSession = info.context["db"]

        # Yeni kullanıcı objesini oluştur
        # Not: Gerçek bir projede şifreyi burada hash'lememiz gerekir.
        new_user = User(
            username=data.username,
            email=data.email,
            password=data.password
        )

        # Veritabanına ekle ve kaydet
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user) # ID'nin oluşması için yeniliyoruz

        # GraphQL UserType formatında geri dön
        return UserType(
            id=new_user.id,
            username=new_user.username,
            email=new_user.email
        )