import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

@strawberry.type
class User:
    id: int
    name: str
    age: int

users = [
    User(id=1, name="Alice", age=25),
    User(id=2, name="Bob", age=30),
]

@strawberry.type
class Query:
    @strawberry.field
    def all_users(self) -> list[User]:
        return users

    @strawberry.field
    def user_by_id(self, id: int) -> User | None:
        return next(user for user in users if user.id == id)

@strawberry.type
class Mutation:
    @strawberry.mutation
    def add_user(self, name: str, age: int) -> User:
        new_user = User(id=len(users)+1, name="Alice", age=25)
        users.append(new_user)
        return new_user

schema = strawberry.Schema(query=Query, mutation=Mutation)
graphql_app = GraphQLRouter(schema)
app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")

