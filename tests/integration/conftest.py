from collections.abc import Sequence
from copy import deepcopy

import pytest
import pytest_asyncio
from sqlalchemy import Result, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import BoardModel, ColumnModel, GroupModel, SprintModel, TaskModel, UserModel
from src.utils.custom_types import AsyncFunc
from tests import fixtures
from tests.utils import bulk_save_models


@pytest_asyncio.fixture
async def setup_boards(
    transaction_session: AsyncSession,
    boards: tuple[dict],
) -> None:
    await bulk_save_models(transaction_session, BoardModel, boards)


@pytest_asyncio.fixture
async def setup_columns(
    transaction_session: AsyncSession,
    columns: tuple[dict],
) -> None:
    await bulk_save_models(transaction_session, ColumnModel, columns)


@pytest_asyncio.fixture
async def setup_groups(
    transaction_session: AsyncSession,
    groups: tuple[dict],
) -> None:
    await bulk_save_models(transaction_session, GroupModel, groups)


@pytest_asyncio.fixture
async def setup_sprints(
    transaction_session: AsyncSession,
    sprints: tuple[dict],
) -> None:
    await bulk_save_models(transaction_session, SprintModel, sprints)


@pytest_asyncio.fixture
async def setup_tasks(
    transaction_session: AsyncSession,
    tasks: tuple[dict],
) -> None:
    await bulk_save_models(transaction_session, TaskModel, tasks)


@pytest_asyncio.fixture
async def setup_users(
    transaction_session: AsyncSession,
    users: tuple[dict],
) -> None:
    await bulk_save_models(transaction_session, UserModel, users)


@pytest_asyncio.fixture
def get_tasks(
    transaction_session: AsyncSession,
) -> AsyncFunc:
    async def _get_tasks() -> Sequence[TaskModel]:
        res: Result = await transaction_session.execute(select(TaskModel))
        return res.scalars().all()

    return _get_tasks


@pytest.fixture
def boards() -> tuple[dict]:
    return deepcopy(fixtures.db_mocks.BOARDS)


@pytest.fixture
def users() -> tuple[dict]:
    return deepcopy(fixtures.db_mocks.USERS)


@pytest.fixture
def columns() -> tuple[dict]:
    return deepcopy(fixtures.db_mocks.COLUMNS)


@pytest.fixture
def groups() -> tuple[dict]:
    return deepcopy(fixtures.db_mocks.GROUPS)


@pytest.fixture
def sprints() -> tuple[dict]:
    return deepcopy(fixtures.db_mocks.SPRINTS)


@pytest.fixture
def tasks() -> tuple[dict]:
    return deepcopy(fixtures.db_mocks.TASKS)


@pytest.fixture
def first_task() -> dict:
    return deepcopy(fixtures.db_mocks.TASKS[0])
