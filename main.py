# main.py
import strawberry
from fastapi import FastAPI, Depends
from strawberry.fastapi import GraphQLRouter
from contextlib import asynccontextmanager
from sqlalchemy.ext.asyncio import AsyncSession

# --- Kendi yazdığımız modüller ---
from core.database import engine, Base, get_db
# Modelleri import etmeliyiz ki uygulama başlarken tablolarını oluşturabilsin
from core.models import User

# GraphQL Sorgu (Read) ve Mutasyon (Create/Update/Delete) sınıflarımız
from gql_api.queries import Query
from gql_api.mutations import Mutation

# --- GraphQL Context (Veritabanı Köprüsü) ---
# FastAPI'nin veritabanı oturumunu Strawberry'nin içine aktarıyoruz
async def get_context(db: AsyncSession = Depends(get_db)):
    return {"db": db}

# --- GraphQL Şema ve Router Ayarları ---
# Şemamızı oluşturuyoruz (Hem Query hem de Mutation'ı bağladık)
schema = strawberry.Schema(query=Query, mutation=Mutation)

# Router'ı oluştururken context_getter ile veritabanı bağlantımızı ekliyoruz
graphql_app = GraphQLRouter(schema, context_getter=get_context)

# --- FastAPI Lifespan (Uygulama Yaşam Döngüsü) ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Uygulama başlarken veritabanı tablolarını otomatik oluşturur
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Uygulama kapanırken burası çalışır (Şu an boş)

# --- FastAPI Ana Uygulaması ---
app = FastAPI(lifespan=lifespan)

# GraphQL rotamızı FastAPI'ye dahil ediyoruz (/graphql adresinden erişilecek)
app.include_router(graphql_app, prefix="/graphql")

# Ana sayfaya (http://127.0.0.1:8000/) girenler için küçük bir yönlendirme mesajı
@app.get("/")
def root():
    return {
        "mesaj": "API başarıyla çalışıyor! 🍓",
        "graphql_arayuzu": "http://127.0.0.1:8000/graphql adresine giderek test edebilirsiniz."
    }