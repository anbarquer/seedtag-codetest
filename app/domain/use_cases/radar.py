# -*- coding: utf-8 -*-

from app.domain.entities.radar import Coordinates, ProtocolType, Scan
from app.domain.repositories.radar import RadarRepo


class RadarUseCase(object):
    repo: RadarRepo

    def __init__(
        self,
        repo: RadarRepo,
    ) -> None:
        self.repo = repo

    async def next_target(
        self,
        protocols: list[ProtocolType],
        scan: list[Scan],
    ) -> Coordinates:
        return await self.repo.next_target(
            protocols=protocols,
            scan=scan,
        )
