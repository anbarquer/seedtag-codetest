# -*- coding: utf-8 -*-

from fastapi import APIRouter, Depends, Body

from app.domain.entities.radar import Coordinates, RadarRequest
from app.domain.use_cases.radar import RadarUseCase
from app.infra.local.repositories.radar import RadarLocalRepo

router = APIRouter()


@router.post(
    path='/',
    response_model=Coordinates,
)
async def get_next_target(
    resource: RadarRequest = Body(...),
    use_case=Depends(
        lambda: RadarUseCase(
            repo=RadarLocalRepo(),
        )
    ),
) -> Coordinates:
    return await use_case.next_target(
        protocols=resource.protocols,
        scan=resource.scan,
    )
