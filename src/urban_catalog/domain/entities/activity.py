from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from uuid import UUID


@dataclass
class Activity:
    """Domain activity — классификация рода деятельности организаций"""
    uid: UUID
    name: str
    parent_uid: UUID | None = None
    parent: Activity | None = field(default=None, repr=False)
    children: list[Activity] = field(default_factory=list, repr=False)

    MAX_DEPTH = 3

    def add_child(self, child: Activity) -> None:
        """Добавляет дочернюю активность с контролем глубины"""
        if self.get_depth() > self.MAX_DEPTH:
            raise ValueError(
                f"Нельзя добавить более {self.MAX_DEPTH} уровней вложенности"
            )
        child.parent = self
        child.parent_uid = self.uid
        self.children.append(child)

    def get_depth(self) -> int:
        """Возвращает глубину текущего узла"""
        depth = 1
        node = self.parent
        while node:
            depth += 1
            node = node.parent
        return depth

    def get_all_descendant_ids(self) -> list[UUID]:
        """Возвращает список uid всех потомков (для SQL-запроса)"""
        ids = [self.uid]
        for child in self.children:
            ids.extend(child.get_all_descendant_ids())
        return ids

    @classmethod
    def create(cls, name: str, parent_uid: UUID | None = None) -> Activity:
        return cls(
            uid=uuid.uuid4(),
            name=name,
            parent_uid=parent_uid,
        )