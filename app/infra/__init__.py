# -*- coding: utf-8 -*-

from typing import Callable, Union

from app.domain.entities.radar import RadarRequest, ProtocolType

PROTOCOL_PREDICATES: dict[str, Callable] = {
    'assist-allies': (lambda x: x.allies is not None),
    'avoid-crossfire': (lambda x: x.allies is None),
    'avoid-mech': (lambda x: x.enemies.type != 'mech'),
    'prioritize-mech': (lambda x: x.enemies.type == 'mech')
}


def filter_protocols(
    protocols: list[ProtocolType],
    scan: list[RadarRequest],
) -> Union[RadarRequest, list[str]]:
    filtered_data: list = []

    for applied_protocol in protocols:
        try:
            source: list = filtered_data if filtered_data else scan
            filtered_data: list = [x for x in source if PROTOCOL_PREDICATES[applied_protocol](x)]
        except KeyError:
            pass  # We're not applying this predicate in here, skipping...

    return filtered_data if filtered_data else scan
