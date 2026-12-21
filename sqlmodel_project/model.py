from sqlmodel import Field, SQLModel
class animal(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    species: str
    age: int | None = None
