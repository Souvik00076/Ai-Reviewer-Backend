from pydantic import BaseModel


class ItemCreateDTO(BaseModel):
    name: str
    description: str | None = None


class ItemUpdateDTO(BaseModel):
    name: str | None = None
    description: str | None = None


class ItemResponseDTO(BaseModel):
    id: int
    name: str
    description: str | None = None
