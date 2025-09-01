# domain/models.py

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field, fields, is_dataclass
from datetime import datetime
from typing import Any, ClassVar, Dict, List, Type, TypeVar, Union

_T = TypeVar("_T", bound="SerializableMixin")


class SerializableMixin:
    """
    Mixin providing JSON‑compatible serialization / deserialization for dataclasses.
    It works recursively – nested dataclasses and containers (list/tuple/dict) are
    converted to plain Python structures that ``json`` can handle.
    """

    # --------------------------------------------------------------------- #
    # Helper methods (private)
    # --------------------------------------------------------------------- #

    @staticmethod
    def _serialize_value(value: Any) -> Any:
        """Convert a single value to a JSON‑compatible representation."""
        if is_dataclass(value):
            return value.to_dict()          # type: ignore[attr-defined]
        if isinstance(value, (list, tuple)):
            return [SerializableMixin._serialize_value(v) for v in value]
        if isinstance(value, dict):
            return {
                k: SerializableMixin._serialize_value(v)
                for k, v in value.items()
            }
        if isinstance(value, datetime):
            # ISO‑8601 string – universally understood
            return value.isoformat()
        return value

    @staticmethod
    def _deserialize_value(
        target_type: Any, raw: Any
    ) -> Any:
        """Convert a raw JSON value back to the expected type."""
        origin = getattr(target_type, "__origin__", None)

        # Handle Optional[X] (Union[X, NoneType])
        if origin is Union:
            args = [a for a in target_type.__args__ if a is not type(None)]
            if len(args) == 1:
                return SerializableMixin._deserialize_value(args[0], raw)
            # Fallback – treat as raw value
            return raw

        # Nested dataclass
        if isinstance(target_type, type) and issubclass(target_type, SerializableMixin):
            return target_type.from_dict(raw)

        # List / Tuple of items
        if origin in (list, List):
            elem_type = target_type.__args__[0]  # type: ignore[index]
            return [
                SerializableMixin._deserialize_value(elem_type, v) for v in raw
            ]

        # Simple builtin types – let Python handle it
        if target_type in (int, float, str, bool):
            return target_type(raw)

        # datetime from ISO string
        if target_type is datetime:
            return datetime.fromisoformat(raw)

        # Fallback: return as‑is
        return raw

    # --------------------------------------------------------------------- #
    # Public API
    # --------------------------------------------------------------------- #

    def to_dict(self) -> Dict[str, Any]:
        """
        Return a dict representation suitable for JSON serialisation.
        Fields with ``None`` values are omitted by default (can be changed).
        """
        result: Dict[str, Any] = {}
        for f in fields(self):
            value = getattr(self, f.name)
            if value is None:
                continue
            result[f.name] = self._serialize_value(value)
        return result

    @classmethod
    def from_dict(cls: Type[_T], data: Union[Dict[str, Any], str]) -> _T:
        """
        Build an instance of ``cls`` from a dict (or JSON string).
        Handles nested dataclasses automatically.
        """
        if isinstance(data, str):
            data = json.loads(data)

        init_kwargs: Dict[str, Any] = {}
        for f in fields(cls):
            raw_value = data.get(f.name, None)
            if raw_value is None:
                # Use default if defined, otherwise keep ``None``
                continue
            init_kwargs[f.name] = cls._deserialize_value(f.type, raw_value)

        return cls(**init_kwargs)  # type: ignore[arg-type]


# -------------------------------------------------------------------------
# Domain models
# -------------------------------------------------------------------------

@dataclass
class Communication(SerializableMixin):
    """
    Пример вспомогательной модели – запись коммуникации с клиентом.
    """
    timestamp: datetime = field(default_factory=datetime.utcnow)
    channel: str = "email"          # e.g. email, phone, chat
    content: str = ""               # Текст сообщения

    def __post_init__(self) -> None:
        if not self.channel:
            raise ValueError("channel must be a non‑empty string")


@dataclass
class Client(SerializableMixin):
    """
    Основная бизнес‑модель – клиент.
    """
    id: int
    name: str
    email: Union[str, None] = None
    phone: Union[str, None] = None
    communications: List[Communication] = field(default_factory=list)

    def add_communication(self, comm: Communication) -> None:
        """Add a new communication record to the client."""
        self.communications.append(comm)


# Exported names for ``from domain.models import *``
__all__: List[str] = ["Client", "Communication"]
