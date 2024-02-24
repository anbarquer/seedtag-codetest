# -*- coding: utf-8 -*-

import logging
from logging.config import dictConfig

from app.core.config import logging_config, settings

dictConfig(logging_config.dict())
logger = logging.getLogger(settings.PROJECT_NAME)
