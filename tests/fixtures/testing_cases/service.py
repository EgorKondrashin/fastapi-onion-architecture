from uuid import UUID, uuid4

import pytest
from sqlalchemy.exc import MultipleResultsFound

from src.schemas.task import StatusEnum, TaskDB
from tests.fixtures.db_mocks import TASKS
from tests.utils import BaseTestCase

TEST_BASE_SERVICE_GET_BY_QUERY_ONE_OR_NONE_PARAMS: list[BaseTestCase] = [
    BaseTestCase(
        data={'title': 'Test 1'},
        expected_data=TaskDB(
            id=UUID('cd30dd01-e737-4f26-b8df-4d65a81e9205'),
            title='Test 1',
            description='First test',
            status=StatusEnum.DONE,
            author_id=UUID('3d3e784f-646a-4ad4-979c-dca5dcea2a28'),
            assignee_id=None,
            column_id=None,
            sprint_id=None,
            board_id=None,
            group_id=None,
        ),
    ),
    BaseTestCase(
        data={'title': 'Learn pytest'},
        expected_data=None,
    ),
    BaseTestCase(
        data={'author_id': UUID('3d3e784f-646a-4ad4-979c-dca5dcea2a28')},
        expected_data=None,
        expected_error=pytest.raises(MultipleResultsFound),
    ),
]

TEST_BASE_SERVICE_GET_BY_QUERY_ALL_PARAMS: list[BaseTestCase] = [
    BaseTestCase(data={'title': 'Test 1'}, expected_data=[TASKS[0]]),
    BaseTestCase(data={'title': 'Learn pytest'}, expected_data=[]),
    BaseTestCase(data={'author_id': UUID('3d3e784f-646a-4ad4-979c-dca5dcea2a28')}, expected_data=[TASKS[0], TASKS[2]]),
]

TEST_BASE_SERVICE_UPDATE_ONE_BY_ID_PARAMS: list[BaseTestCase] = [
    BaseTestCase(
        data={'_id': TASKS[1]['id'], 'status': StatusEnum.IN_PROGRESS},
        expected_data=TaskDB(
            id=UUID('ab582687-bbe3-4117-9073-97c75a68b833'),
            title='Test 2',
            description='Second test',
            status=StatusEnum.IN_PROGRESS,
            author_id=UUID('d5621653-f72b-4124-98e6-79c5d9c2dc2b'),
            assignee_id=UUID('d5621653-f72b-4124-98e6-79c5d9c2dc2b'),
            column_id=UUID('4e99c7e5-becd-468c-bfcf-a78bf5b539bf'),
            sprint_id=UUID('ed6424b7-e1ca-43c4-8966-ccc31aea296e'),
            board_id=UUID('9aff97eb-8b16-47d8-8ddc-dcdadb286d61'),
            group_id=UUID('180f59d2-c2a8-405b-9caa-c5b89be05f11'),
        ),
    ),
]

TEST_BASE_SERVICE_DELETE_BY_QUERY_PARAMS: list[BaseTestCase] = [
    BaseTestCase(data={'id': TASKS[0]['id']}, expected_data=TASKS[1:]),
    BaseTestCase(data={'author_id': UUID('3d3e784f-646a-4ad4-979c-dca5dcea2a28')}, expected_data=[TASKS[1]]),
    BaseTestCase(data={'id': uuid4()}, expected_data=TASKS),
    BaseTestCase(data={}, expected_data=[]),
]
