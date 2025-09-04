# domain/repositories.py
"""
Интерфейс (протокол) репозитория клиентов.

Позволяет подменять конкретную реализацию (JSON‑файлы, БД, мок‑объекты)
в тестах и в будущих версиях проекта.
"""

from __future__ import annotations

from typing import Protocol, List, Optional
from uuid import UUID

# Импорт модели клиента – она уже описана в `domain/models.py`
# (см. шаг 1.2: dataclass‑модели с методами to_dict / from_dict)
from .models import Client


class IClientRepository(Protocol):
    """
    Протокол репозитория клиентов.

    Любая реализация, удовлетворяющая этим методам, может быть использована
    сервисным слоем.
    """

    def get_client(self, client_id: UUID) -> Optional[Client]:
        """Возвращает клиента по его идентификатору или None, если не найден."""
        ...

    def create_client(self, client: Client) -> None:
        """Сохраняет нового клиента."""
        ...

    def list_clients(self) -> List[Client]:
        """Возвращает список всех клиентов."""
        ...

    # При желании можно добавить дополнительные методы,
    # например, update/delete – они будут реализованы в конкретных репозиториях.
