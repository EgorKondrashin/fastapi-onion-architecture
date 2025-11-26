from httpx import AsyncClient
import pytest

from tests.fixtures import testing_cases
from tests.utils import RequestTestCase, prepare_payload


class TestTaskRouter:
    @staticmethod
    @pytest.mark.usefixtures(
        'setup_boards',
        'setup_columns',
        'setup_groups',
        'setup_sprints',
        'setup_users',
    )
    @pytest.mark.parametrize('case', testing_cases.TEST_TASK_ROUTE_CREATE_PARAMS)
    async def test_create(
        case: RequestTestCase,
        async_client: AsyncClient,
    ) -> None:
        with case.expected_error:
            response = await async_client.post(case.url, json=case.data, headers=case.headers)
            assert response.status_code == case.expected_status
            assert prepare_payload(response, ['id']) == case.expected_data

    @staticmethod
    @pytest.mark.usefixtures(
        'setup_boards',
        'setup_columns',
        'setup_groups',
        'setup_sprints',
        'setup_users',
        'setup_tasks',
    )
    @pytest.mark.parametrize('case', testing_cases.TEST_TASK_ROUTE_GET_PARAMS)
    async def test_get(
        case: RequestTestCase,
        async_client: AsyncClient,
    ) -> None:
        with case.expected_error:
            response = await async_client.get(case.url, headers=case.headers)
            assert response.status_code == case.expected_status
            assert prepare_payload(response) == case.expected_data
