from itertools import count

from app.dtos.item_dto import ItemCreateDTO, ItemResponseDTO, ItemUpdateDTO


class ItemService:
    """In-memory item store. Swap internals for a real DB later (schemas in app/lib)."""

    def __init__(self) -> None:
        self._items: dict[int, ItemResponseDTO] = {}
        self._ids = count(1)

    def list_items(self) -> list[ItemResponseDTO]:
        return list(self._items.values())

    def get_item(self, item_id: int) -> ItemResponseDTO | None:
        return self._items.get(item_id)

    def create_item(self, data: ItemCreateDTO) -> ItemResponseDTO:
        item = ItemResponseDTO(id=next(self._ids), **data.model_dump())
        self._items[item.id] = item
        return item

    def update_item(self, item_id: int, data: ItemUpdateDTO) -> ItemResponseDTO | None:
        item = self._items.get(item_id)
        if item is None:
            return None
        updated = item.model_copy(update=data.model_dump(exclude_unset=True))
        self._items[item_id] = updated
        return updated

    def delete_item(self, item_id: int) -> bool:
        return self._items.pop(item_id, None) is not None


item_service = ItemService()
