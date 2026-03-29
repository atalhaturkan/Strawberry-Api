# gql_api/types.py
import strawberry

# Dışarıya döneceğimiz veri tipi (Password alanını gizliyoruz!)
@strawberry.type
class UserType:
    id: int
    username: str
    email: str

# Kullanıcı oluştururken bizden istenecek veri tipi
@strawberry.input
class CreateUserInput:
    username: str
    email: str
    password: str