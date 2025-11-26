from enum import Enum as PyEnum
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import Enum as SQLAlchemyEnum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.models import BaseModel
from src.models.mixins import CreatedAtMixin, UuidPkMixin
from src.schemas.task import TaskDB

if TYPE_CHECKING:
    from src.models import UserModel


class TaskStatusEnum(PyEnum):
    todo = 'todo'
    in_progress = 'in_progress'
    done = 'done'


class TaskModel(
    BaseModel,
    UuidPkMixin,
    CreatedAtMixin,
):
    __tablename__ = 'tasks'
    title: Mapped[str] = mapped_column(
        String(255),
        comment='Название задачи.',
    )
    description: Mapped[str] = mapped_column(
        Text,
        comment='Описание задачи.',
    )
    status: Mapped[TaskStatusEnum] = mapped_column(
        SQLAlchemyEnum(
            TaskStatusEnum,
            name='task_status',
        ),
        default=TaskStatusEnum.todo,
        server_default='todo',
    )
    author_id: Mapped[UUID] = mapped_column(
        ForeignKey('users.id'),
        comment='Внешний ключ с таблицей users. (Автор задачи)',
        index=True,
    )
    assignee_id: Mapped[UUID | None] = mapped_column(
        ForeignKey('users.id'),
        comment='Внешний ключ с таблицей users. (Ответственный за выполнение задачи)',
        index=True,
    )
    column_id: Mapped[UUID | None] = mapped_column(
        ForeignKey('columns.id'),
        comment='Внешний ключ с таблицей columns.',
    )
    sprint_id: Mapped[UUID | None] = mapped_column(
        ForeignKey('sprints.id'),
        comment='Внешний ключ с таблицей sprints.',
        index=True,
    )
    board_id: Mapped[UUID | None] = mapped_column(
        ForeignKey('boards.id'),
        comment='Внешний ключ с таблицей boards.',
        index=True,
    )
    group_id: Mapped[UUID | None] = mapped_column(
        ForeignKey('groups.id'),
        comment='Внешний ключ с таблицей groups.',
        index=True,
    )
    watchers: Mapped[list['UserModel']] = relationship(
        secondary='task_watchers',
        back_populates='task_watching',
        lazy='raise',
    )
    executors: Mapped[list['UserModel']] = relationship(
        secondary='task_executors',
        back_populates='task_executoring',
        lazy='raise',
    )

    def to_schema(
        self,
    ) -> TaskDB:
        return TaskDB(**self.__dict__)
