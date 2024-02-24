# -*- coding: utf-8 -*-

from abc import ABCMeta, abstractmethod
from typing import Any


class RadarRepo(metaclass=ABCMeta):
    @abstractmethod
    async def next_target(
        self,
        *args,
        **kwargs,
    ) -> Any:
        raise NotImplementedError
