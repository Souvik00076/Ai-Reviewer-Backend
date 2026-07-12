from fastapi import APIRouter, HTTPException, status

from app.dtos.item_dto import ItemCreateDTO, ItemResponseDTO, ItemUpdateDTO
from app.services.item_service import item_service

router = APIRouter(prefix="/items", tags=["items"])


@router.get("", response_model=list[ItemResponseDTO])
def list_items():
    return item_service.list_items()


@router.get("/{item_id}", response_model=ItemResponseDTO)
def get_item(item_id: int):
    item = item_service.get_item(item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@router.post("", response_model=ItemResponseDTO, status_code=status.HTTP_201_CREATED)
def create_item(data: ItemCreateDTO):
    return item_service.create_item(data)


@router.patch("/{item_id}", response_model=ItemResponseDTO)
def update_item(item_id: int, data: ItemUpdateDTO):
    item = item_service.update_item(item_id, data)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    if not item_service.delete_item(item_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
