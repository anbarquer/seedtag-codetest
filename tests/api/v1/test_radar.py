# -*- coding: utf-8 -*-

from functools import partial

import pytest
from fastapi import status
from httpx import AsyncClient

from app.core.config import settings
from app.main import app


@pytest.mark.asyncio
async def test_radar_ok():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        response = await test_client.post(
            url='/api/v1/radar/',
            json={
                'protocols':
                    [
                        'avoid-mech'
                    ],
                'scan': [
                    {
                        'coordinates': {
                            'x': 0,
                            'y': 40},
                        'enemies': {
                            'type': 'mech',
                            'number': 10
                        }
                    },
                    {
                        'coordinates': {
                            'x': 0,
                            'y': 80
                        },
                        'allies': 5,
                        'enemies': {
                            'type': 'mech',
                            'number': 1
                        }
                    }]
            }
        )

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {
        'x': 0,
        'y': 40
    }


@pytest.mark.asyncio
async def test_wrong_enemy_type_payload_error():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        response = await test_client.post(
            url='/api/v1/radar/',
            json={
                'protocols':
                    [
                        'avoid-mech'
                    ],
                'scan': [
                    {
                        'coordinates': {
                            'x': 0,
                            'y': 40},
                        'enemies': {
                            'type': 'mecha',
                            'number': 10
                        }
                    },
                    {
                        'coordinates': {
                            'x': 0,
                            'y': 80
                        },
                        'allies': 5,
                        'enemies': {
                            'type': 'mech',
                            'number': 1
                        }
                    }
                ]
            }
        )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    assert response.json() == {
        'detail': [
            {
                'loc': [
                    'body',
                    'scan',
                    0,
                    'enemies',
                    'type'
                ],
                'msg': "value is not a valid enumeration member; permitted: 'soldier', 'mech'",
                'type': 'type_error.enum',
                'ctx': {
                    'enum_values': [
                        'soldier',
                        'mech'
                    ]
                }
            }
        ]
    }


@pytest.mark.asyncio
async def test_wrong_protocol_payload_error():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        response = await test_client.post(
            url='/api/v1/radar/',
            json={
                'protocols':
                    [
                        'avoid-mecha'
                    ],
                'scan': [
                    {
                        'coordinates': {
                            'x': 0,
                            'y': 40},
                        'enemies': {
                            'type': 'soldier',
                            'number': 10
                        }
                    },
                    {
                        'coordinates': {
                            'x': 0,
                            'y': 80
                        },
                        'allies': 5,
                        'enemies': {
                            'type': 'mech',
                            'number': 1
                        }
                    }
                ]
            }
        )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    assert response.json() == {
        'detail': [
            {
                'loc': [
                    'body',
                    'protocols',
                    0
                ],
                'msg': "value is not a valid enumeration member; permitted:"
                       " 'closest-enemies', 'furthest-enemies', 'assist-allies', 'avoid-crossfire', "
                       "'prioritize-mech', 'avoid-mech'", 'type': 'type_error.enum',
                'ctx': {
                    'enum_values': [
                        'closest-enemies',
                        'furthest-enemies',
                        'assist-allies',
                        'avoid-crossfire',
                        'prioritize-mech',
                        'avoid-mech'
                    ]
                }
            }
        ]
    }


@pytest.mark.asyncio
async def test_missing_payload_error():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        response = await test_client.post(
            url='/api/v1/radar/',
        )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    assert response.json() == {
        'detail': [
            {
                'loc': [
                    'body'
                ],
                'msg': 'field required',
                'type': 'value_error.missing'
            }
        ]
    }


@pytest.mark.asyncio
async def test_method_not_allowed():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        for req in (
            partial(test_client.get),
            partial(test_client.put),
            partial(test_client.delete),
            partial(test_client.head),
            partial(test_client.options),
        ):
            response = await req(
                url='/api/v1/radar/',
            )
            assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
