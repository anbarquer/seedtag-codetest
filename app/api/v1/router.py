# -*- coding: utf-8 -*-

from fastapi import APIRouter

from app.api.v1.endpoints import radar

v1_router = APIRouter()

v1_router.include_router(radar.router, prefix='/radar', tags=['radar'])
