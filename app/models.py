from pydantic import BaseModel


class Survey(BaseModel):
    id: int
    name: str
    done: bool = False
    owner: str | None = None
