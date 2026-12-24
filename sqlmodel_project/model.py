from sqlmodel import Field, SQLModel
class animal(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    species: str = Field(index=True)
    age: int | None = Field(default=None, index=True)

    # index is there to use the column in the where clause of the query, it will make the query faster
