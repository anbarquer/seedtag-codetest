# -*- coding: utf-8 -*-

import math
from operator import itemgetter

from app.core.config import settings
from app.domain.entities.radar import RadarRequest, ProtocolType, Coordinates
from app.domain.repositories.radar import RadarRepo
from app.infra import filter_protocols


class RadarLocalRepo(RadarRepo):
    async def next_target(
        self,
        protocols: list[ProtocolType],
        scan: list[RadarRequest],
    ) -> Coordinates:

        filtered: list = filter_protocols(
            protocols=protocols,
            scan=scan,
        )

        values: list[tuple] = list(
            filter(
                lambda c: c[2] <= settings.MAX_DISTANCE,  # Remove points which are further than max (see settings)
                map(
                    lambda c: (  # Extract coordinates from payload and calculate distance (euclidean)
                        c.coordinates.x,
                        c.coordinates.y,
                        math.dist((c.coordinates.x, c.coordinates.y), (0, 0))
                    ), filtered)
            )
        )

        # use in operator in match clause
        # https://stackoverflow.com/questions/72642843/using-the-in-operator-in-python-3-10-match-case
        match protocols:
            case _ if ProtocolType.furthest_enemies in protocols:
                x, y, _ = max(values, key=itemgetter(2))
            case _ if ProtocolType.closest_enemies in protocols:
                x, y, _ = min(values, key=itemgetter(2))
            case _:
                coords, *_ = values
                x, y, _ = coords

        return Coordinates(
            x=x,
            y=y
        )
