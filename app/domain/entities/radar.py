# -*- coding: utf-8 -*-

from enum import Enum
from typing import Optional

from pydantic import BaseModel


class EnemyType(str, Enum):
    soldier: str = 'soldier'
    mech: str = 'mech'


class ProtocolType(str, Enum):
    closest_enemies: str = 'closest-enemies'
    furthest_enemies: str = 'furthest-enemies'
    assist_allies: str = 'assist-allies'
    avoid_crossfire: str = 'avoid-crossfire'
    prioritize_mech: str = 'prioritize-mech'
    avoid_mech: str = 'avoid-mech'


class Coordinates(BaseModel):
    x: int
    y: int


class Enemy(BaseModel):
    type: EnemyType
    number: int


class Scan(BaseModel):
    coordinates: Coordinates
    enemies: Enemy
    allies: Optional[int]


class RadarRequest(BaseModel):
    protocols: list[ProtocolType]
    scan: list[Scan]
