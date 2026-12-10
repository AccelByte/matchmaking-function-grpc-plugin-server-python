# Copyright (c) 2026 AccelByte Inc. All Rights Reserved.
# This is licensed software from AccelByte Inc, for limitations
# and restrictions contact your company contract manager.

"""SERVICE_LOG_LEVEL: a stdlib level name or a number keeps its meaning, and any other value is
parsed like LOG_LEVEL (unknown falls back to info) instead of failing startup."""

import logging
import uuid

import pytest
from environs import Env

from .app import App


def _app_logger_level(monkeypatch, value):
    if value is None:
        monkeypatch.delenv("SERVICE_LOG_LEVEL", raising=False)
    else:
        monkeypatch.setenv("SERVICE_LOG_LEVEL", value)
    logger = logging.getLogger(f"test-app-{uuid.uuid4()}")
    App(env=Env(), logger=logger)
    return logger.level


@pytest.mark.parametrize(
    "value, want",
    [
        (None, logging.NOTSET),
        ("", logging.NOTSET),
        ("debug", logging.DEBUG),
        ("WARN", logging.WARNING),
        ("fatal", logging.CRITICAL),
        ("critical", logging.CRITICAL),
        ("10", logging.DEBUG),
        (" error ", logging.ERROR),
        ("panic", logging.ERROR),
        ("nonsense", logging.INFO),
    ],
    ids=[
        "unset",
        "empty",
        "debug",
        "upper-case",
        "fatal",
        "critical",
        "number",
        "padded",
        "alias",
        "unknown",
    ],
)
def test_service_log_level(monkeypatch, value, want):
    assert _app_logger_level(monkeypatch, value) == want
