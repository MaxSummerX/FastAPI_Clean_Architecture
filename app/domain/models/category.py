from dataclasses import dataclass


@dataclass
class Category:
    name: str
    id: int | None = None

    # Здесь также может быть доменная логика, если таковая имеется
    def is_valid(self) -> bool:
        return len(self.name.strip()) > 0
